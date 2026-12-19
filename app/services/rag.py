import hashlib
import re
from difflib import SequenceMatcher
from pathlib import Path

import chromadb
import fitz

from app.config import get_settings


class RagService:
    def __init__(self) -> None:
        settings = get_settings()
        persist_directory = Path(settings.chroma_persist_directory)
        if not persist_directory.is_absolute():
            persist_directory = Path(__file__).resolve().parents[2] / persist_directory
        persist_directory.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(path=str(persist_directory))
        self.collection = self.client.get_or_create_collection("itassist_documents")

    @staticmethod
    def hash_embedding(text: str, dimensions: int = 384) -> list[float]:
        values = []
        digest = hashlib.sha256(text.lower().encode()).digest()
        for index in range(dimensions):
            seed = digest[index % len(digest)] + index * 17
            values.append(((seed % 200) - 100) / 100.0)
        return values

    def ingest(self, document_id: str, filename: str, pdf_bytes: bytes) -> int:
        pdf = fitz.open(stream=pdf_bytes, filetype="pdf")
        chunks = []
        metadatas = []
        ids = []

        chunk_index = 0
        for page_number, page in enumerate(pdf, start=1):
            text = " ".join(page.get_text("text").split())
            if not text:
                continue
            words = text.split()
            for start in range(0, len(words), 220):
                chunk = " ".join(words[start:start + 300])
                if len(chunk) < 30:
                    continue
                chunk_id = f"{document_id}-{chunk_index}"
                chunks.append(chunk)
                metadatas.append({
                    "document_id": document_id,
                    "filename": filename,
                    "page": page_number,
                })
                ids.append(chunk_id)
                chunk_index += 1

        if not chunks:
            raise ValueError("The PDF contains no extractable text. It may be scanned or empty.")

        embeddings = [self.hash_embedding(chunk) for chunk in chunks]
        self.collection.upsert(ids=ids, embeddings=embeddings, documents=chunks, metadatas=metadatas)
        return len(chunks)

    def retrieve(self, question: str, limit: int = 4) -> list[dict]:
        if self.collection.count() == 0:
            return []
        query_terms = set(re.findall(r"[a-z0-9]+", question.lower()))
        if not query_terms:
            return []
        candidate_count = min(max(limit * 5, limit), self.collection.count())
        result = self.collection.query(
            query_embeddings=[self.hash_embedding(question)],
            n_results=candidate_count,
        )
        documents = result.get("documents", [[]])[0]
        metadatas = result.get("metadatas", [[]])[0]
        distances = result.get("distances", [[]])[0]
        passages = [
            {"text": text, "metadata": metadata, "distance": distance}
            for text, metadata, distance in zip(documents, metadatas, distances)
        ]
        for passage in passages:
            text = passage["text"].lower()
            text_terms = set(re.findall(r"[a-z0-9]+", text))
            matching_terms = query_terms & text_terms
            overlap = len(matching_terms) / max(len(query_terms), 1)
            phrase_match = SequenceMatcher(None, question.lower(), text).ratio()
            passage["relevance_score"] = overlap * 0.75 + phrase_match * 0.25
            passage["matching_terms"] = len(matching_terms)

        passages.sort(key=lambda item: item["relevance_score"], reverse=True)
        return [
            passage
            for passage in passages
            if passage["matching_terms"] > 0 and passage["relevance_score"] >= 0.2
        ][:limit]

    def remove_document(self, document_id: str) -> None:
        if self.collection.count() == 0:
            return
        existing = self.collection.get(where={"document_id": document_id})
        if existing and existing.get("ids"):
            self.collection.delete(ids=existing["ids"])
