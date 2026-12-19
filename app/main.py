import json
import uuid
from datetime import datetime

from fastapi import Depends, FastAPI, HTTPException, UploadFile, File, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.auth import create_access_token, get_current_user, hash_password, require_roles, verify_password
from app.config import get_settings
from app.database import Base, engine, get_db
from app.models import AuditLog, Conversation, Document, Message, Ticket, TicketComment, User
from app.schemas import ChatRequest, CommentCreate, LoginRequest, SignupRequest, TicketCreate, TicketUpdate, UserUpdate
from app.services.ai import AiService
from app.services.rag import RagService

app = FastAPI(title="ITAssist API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

Base.metadata.create_all(bind=engine)
ai_service = AiService()
rag_service = RagService()


def seed_users(db: Session) -> None:
    demo_users = [
        ("employee-1", "Alex Employee", "employee@itassist.local", "employee123", "Employee"),
        ("agent-1", "Morgan Agent", "agent@itassist.local", "agent123", "Agent"),
        ("admin-1", "Jordan Admin", "admin@itassist.local", "admin123", "Administrator"),
    ]
    for user_id, name, email, password, role in demo_users:
        if not db.query(User).filter(User.email == email).first():
            db.add(User(user_id=user_id, name=name, email=email, password_hash=hash_password(password), role=role))
    db.commit()


@app.on_event("startup")
def startup() -> None:
    db = next(get_db())
    try:
        seed_users(db)
    finally:
        db.close()


def add_audit(db: Session, actor_id: str | None, action: str, details: str = "") -> None:
    db.add(AuditLog(log_id=str(uuid.uuid4()), actor_id=actor_id, action=action, details=details))
    db.commit()


@app.get("/api/v1/health")
def health():
    return {"status": "ok", "service": "ITAssist", "timestamp": datetime.utcnow().isoformat()}


@app.post("/api/v1/auth/login")
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    email = payload.email.strip().lower()
    user = db.query(User).filter(User.email == email, User.is_active.is_(True)).first()
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_access_token(user.user_id, user.role)
    return {"access_token": token, "token_type": "bearer", "user": {"user_id": user.user_id, "name": user.name, "email": user.email, "role": user.role}}


@app.post("/api/v1/auth/signup")
def signup(payload: SignupRequest, db: Session = Depends(get_db)):
    name = payload.name.strip()
    email = payload.email.strip().lower()

    if len(name) < 2:
        raise HTTPException(status_code=400, detail="Enter a valid name")
    if "@" not in email or "." not in email.rsplit("@", 1)[-1]:
        raise HTTPException(status_code=400, detail="Enter a valid email address")
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=409, detail="An account with this email already exists")

    user = User(
        user_id=str(uuid.uuid4()),
        name=name,
        email=email,
        password_hash=hash_password(payload.password),
        role="Employee",
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token(user.user_id, user.role)
    add_audit(db, user.user_id, "user.created", user.email)
    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "user_id": user.user_id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
        },
    }


@app.post("/api/v1/auth/logout")
def logout(user: User = Depends(get_current_user)):
    return {"status": "logged_out"}


@app.get("/api/v1/users/me")
def me(user: User = Depends(get_current_user)):
    return {"user_id": user.user_id, "name": user.name, "email": user.email, "role": user.role}


@app.post("/api/v1/chat/conversations")
def create_conversation(title: str = "New IT conversation", user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    conversation = Conversation(conversation_id=str(uuid.uuid4()), user_id=user.user_id, title=title)
    db.add(conversation)
    db.commit()
    return {"conversation_id": conversation.conversation_id, "title": conversation.title, "status": conversation.status}


@app.get("/api/v1/chat/conversations")
def list_conversations(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if user.role in ("Agent", "Administrator"):
        conversations = db.query(Conversation).order_by(Conversation.updated_at.desc()).all()
    else:
        conversations = db.query(Conversation).filter(Conversation.user_id == user.user_id).order_by(Conversation.updated_at.desc()).all()
    return [{"conversation_id": c.conversation_id, "title": c.title, "status": c.status, "updated_at": c.updated_at.isoformat()} for c in conversations]


@app.get("/api/v1/chat/conversations/{conversation_id}")
def get_conversation(conversation_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    conversation = db.query(Conversation).filter(Conversation.conversation_id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    if user.role == "Employee" and conversation.user_id != user.user_id:
        raise HTTPException(status_code=403, detail="You cannot access this conversation")
    messages = db.query(Message).filter(Message.conversation_id == conversation_id).order_by(Message.created_at.asc()).all()
    message_rows = [
        {
            "message_id": m.message_id,
            "sender": m.sender,
            "content": m.content,
            "created_at": m.created_at.isoformat(),
            "sources": json.loads(m.sources or "[]"),
        }
        for m in messages
    ]
    return {
        "conversation_id": conversation.conversation_id,
        "title": conversation.title,
        "status": conversation.status,
        "messages": message_rows,
    }


@app.patch("/api/v1/chat/conversations/{conversation_id}/resolve")
def resolve_conversation(conversation_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    conversation = db.query(Conversation).filter(Conversation.conversation_id == conversation_id).first()
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    if user.role == "Employee" and conversation.user_id != user.user_id:
        raise HTTPException(status_code=403, detail="You cannot access this conversation")
    conversation.status = "Resolved"
    conversation.updated_at = datetime.utcnow()
    db.commit()
    return {"conversation_id": conversation.conversation_id, "status": conversation.status}


@app.post("/api/v1/chat/messages")
async def chat(payload: ChatRequest, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if len(payload.message.strip()) < 2:
        raise HTTPException(status_code=400, detail="Message is too short")
    conversation = None
    if payload.conversation_id:
        conversation = db.query(Conversation).filter(Conversation.conversation_id == payload.conversation_id).first()
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        if user.role == "Employee" and conversation.user_id != user.user_id:
            raise HTTPException(status_code=403, detail="You cannot access this conversation")
    if not conversation:
        conversation = Conversation(conversation_id=str(uuid.uuid4()), user_id=user.user_id, title=payload.message[:60])
        db.add(conversation)
        db.commit()

    db.add(Message(message_id=str(uuid.uuid4()), conversation_id=conversation.conversation_id, sender="Employee", content=payload.message))
    db.commit()

    history = db.query(Message).filter(Message.conversation_id == conversation.conversation_id).order_by(Message.created_at.asc()).all()
    passages = []
    result = await ai_service.generate(payload.message, [{"sender": m.sender, "content": m.content} for m in history], passages)
    sources = [{"title": p["metadata"].get("filename", "Document"), "page": p["metadata"].get("page"), "distance": p["distance"]} for p in result["sources"]]
    db.add(Message(message_id=str(uuid.uuid4()), conversation_id=conversation.conversation_id, sender="Assistant", content=result["answer"], sources=json.dumps(sources)))
    conversation.updated_at = datetime.utcnow()
    db.commit()
    return {"conversation_id": conversation.conversation_id, "answer": result["answer"], "sources": sources}


@app.post("/api/v1/documents")
async def upload_document(file: UploadFile = File(...), user: User = Depends(require_roles("Administrator")), db: Session = Depends(get_db)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    content = await file.read()
    if len(content) > get_settings().max_upload_mb * 1024 * 1024:
        raise HTTPException(status_code=400, detail="PDF exceeds the configured file-size limit")

    document = Document(document_id=str(uuid.uuid4()), filename=file.filename, uploaded_by=user.user_id, processing_status="Processing")
    db.add(document)
    db.commit()
    try:
        chunk_count = rag_service.ingest(document.document_id, document.filename, content)
        document.processing_status = "Indexed"
        document.chunk_count = chunk_count
        document.error = ""
    except Exception as exc:
        document.processing_status = "Failed"
        document.error = str(exc)
    db.commit()
    add_audit(db, user.user_id, "document.ingested", f"{document.filename}: {document.processing_status}")
    return {"document_id": document.document_id, "filename": document.filename, "processing_status": document.processing_status, "chunk_count": document.chunk_count, "error": document.error}


@app.get("/api/v1/documents")
def list_documents(user: User = Depends(require_roles("Administrator")), db: Session = Depends(get_db)):
    documents = db.query(Document).order_by(Document.uploaded_at.desc()).all()
    return [{"document_id": d.document_id, "filename": d.filename, "processing_status": d.processing_status, "chunk_count": d.chunk_count, "version": d.version, "uploaded_at": d.uploaded_at.isoformat(), "error": d.error} for d in documents]


@app.delete("/api/v1/documents/{document_id}")
def delete_document(document_id: str, user: User = Depends(require_roles("Administrator")), db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.document_id == document_id).first()
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    rag_service.remove_document(document_id)
    db.delete(document)
    db.commit()
    add_audit(db, user.user_id, "document.deleted", document.filename)
    return {"status": "deleted"}


@app.post("/api/v1/tickets")
def create_ticket(payload: TicketCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    conversation = None
    if payload.conversation_id:
        conversation = db.query(Conversation).filter(Conversation.conversation_id == payload.conversation_id).first()
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
        if user.role == "Employee" and conversation.user_id != user.user_id:
            raise HTTPException(status_code=403, detail="You cannot access this conversation")
    ticket = Ticket(ticket_id="TKT-" + str(uuid.uuid4())[:8].upper(), requester_id=user.user_id, conversation_id=payload.conversation_id, title=payload.title, description=payload.description, category=payload.category, priority=payload.priority)
    db.add(ticket)
    if conversation:
        conversation.status = "Escalated"
    db.commit()
    add_audit(db, user.user_id, "ticket.created", ticket.ticket_id)
    return {"ticket_id": ticket.ticket_id, "status": ticket.status, "created_at": ticket.created_at.isoformat()}


@app.get("/api/v1/tickets")
def list_tickets(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if user.role == "Employee":
        tickets = db.query(Ticket).filter(Ticket.requester_id == user.user_id).order_by(Ticket.updated_at.desc()).all()
    else:
        tickets = db.query(Ticket).order_by(Ticket.updated_at.desc()).all()
    return [{"ticket_id": t.ticket_id, "title": t.title, "category": t.category, "priority": t.priority, "status": t.status, "assigned_to": t.assigned_to, "created_at": t.created_at.isoformat()} for t in tickets]


@app.get("/api/v1/tickets/{ticket_id}")
def get_ticket(ticket_id: str, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.ticket_id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    if user.role == "Employee" and ticket.requester_id != user.user_id:
        raise HTTPException(status_code=403, detail="You cannot access this ticket")
    comments = db.query(TicketComment).filter(TicketComment.ticket_id == ticket_id).order_by(TicketComment.created_at.asc()).all()
    conversation_messages = []
    if ticket.conversation_id:
        conversation_messages = db.query(Message).filter(Message.conversation_id == ticket.conversation_id).order_by(Message.created_at.asc()).all()
    return {"ticket_id": ticket.ticket_id, "requester_id": ticket.requester_id, "title": ticket.title, "description": ticket.description, "category": ticket.category, "priority": ticket.priority, "status": ticket.status, "assigned_to": ticket.assigned_to, "resolution_notes": ticket.resolution_notes, "created_at": ticket.created_at.isoformat(), "comments": [{"content": c.content, "internal": c.internal, "created_at": c.created_at.isoformat()} for c in comments if user.role != "Employee" or not c.internal], "conversation": [{"sender": m.sender, "content": m.content, "created_at": m.created_at.isoformat()} for m in conversation_messages]}


@app.patch("/api/v1/tickets/{ticket_id}")
def update_ticket(ticket_id: str, payload: TicketUpdate, user: User = Depends(require_roles("Agent", "Administrator")), db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.ticket_id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    if payload.status:
        ticket.status = payload.status
    if payload.assigned_to:
        ticket.assigned_to = payload.assigned_to
    if payload.resolution_notes is not None:
        ticket.resolution_notes = payload.resolution_notes
    ticket.updated_at = datetime.utcnow()
    db.commit()
    add_audit(db, user.user_id, "ticket.updated", ticket.ticket_id)
    return {"ticket_id": ticket.ticket_id, "status": ticket.status, "assigned_to": ticket.assigned_to}


@app.post("/api/v1/tickets/{ticket_id}/comments")
def add_comment(ticket_id: str, payload: CommentCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    ticket = db.query(Ticket).filter(Ticket.ticket_id == ticket_id).first()
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    if user.role == "Employee" and ticket.requester_id != user.user_id:
        raise HTTPException(status_code=403, detail="You cannot comment on this ticket")
    if payload.internal and user.role == "Employee":
        raise HTTPException(status_code=403, detail="Employees cannot create internal comments")
    comment = TicketComment(comment_id=str(uuid.uuid4()), ticket_id=ticket_id, author_id=user.user_id, content=payload.content, internal=payload.internal)
    db.add(comment)
    db.commit()
    return {"status": "comment_added"}


@app.get("/api/v1/admin/metrics")
def metrics(user: User = Depends(require_roles("Administrator")), db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()
    documents = db.query(Document).all()
    conversations = db.query(Conversation).all()
    status_counts = {}
    category_counts = {}
    for ticket in tickets:
        status_counts[ticket.status] = status_counts.get(ticket.status, 0) + 1
        category_counts[ticket.category] = category_counts.get(ticket.category, 0) + 1
    return {"ticket_count": len(tickets), "conversation_count": len(conversations), "document_count": len(documents), "status_counts": status_counts, "category_counts": category_counts, "failed_documents": sum(d.processing_status == "Failed" for d in documents)}


@app.get("/api/v1/admin/users")
def list_users(user: User = Depends(require_roles("Administrator")), db: Session = Depends(get_db)):
    users = db.query(User).order_by(User.created_at.asc()).all()
    return [{"user_id": u.user_id, "name": u.name, "email": u.email, "role": u.role, "is_active": u.is_active} for u in users]


@app.patch("/api/v1/admin/users/{user_id}")
def update_user(user_id: str, payload: UserUpdate, user: User = Depends(require_roles("Administrator")), db: Session = Depends(get_db)):
    target = db.query(User).filter(User.user_id == user_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="User not found")
    if payload.name is not None:
        target.name = payload.name
    if payload.role is not None:
        if payload.role not in ("Employee", "Agent", "Administrator"):
            raise HTTPException(status_code=400, detail="Invalid role")
        target.role = payload.role
    if payload.is_active is not None:
        target.is_active = payload.is_active
    db.commit()
    add_audit(db, user.user_id, "user.updated", target.email)
    return {"user_id": target.user_id, "name": target.name, "role": target.role, "is_active": target.is_active}
