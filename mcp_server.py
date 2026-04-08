from mcp.server.fastmcp import FastMCP
import os
from sqlmodel import select
from db import get_session, Task, Event, Note

# Create an MCP server using FastMCP
mcp = FastMCP("AlloyDB_MultiAgent_Server")

@mcp.tool()
def create_task(title: str, description: str) -> str:
    """Create a new task in the database."""
    session = next(get_session())
    task = Task(title=title, description=description)
    session.add(task)
    session.commit()
    session.refresh(task)
    return f"Task created successfully with id: {task.id}"

@mcp.tool()
def get_tasks() -> str:
    """Get all tasks currently stored."""
    session = next(get_session())
    tasks = session.exec(select(Task)).all()
    if not tasks:
        return "No tasks found."
    return "\n".join([f"[{t.id}] {t.title} - {t.status}: {t.description}" for t in tasks])

@mcp.tool()
def create_event(title: str, start_time: str, end_time: str) -> str:
    """Schedule a new event on the calendar."""
    session = next(get_session())
    event = Event(title=title, start_time=start_time, end_time=end_time)
    session.add(event)
    session.commit()
    session.refresh(event)
    return f"Event scheduled successfully with id: {event.id}"

@mcp.tool()
def get_events() -> str:
    """Get all calendar events."""
    session = next(get_session())
    events = session.exec(select(Event)).all()
    if not events:
        return "No events found."
    return "\n".join([f"[{e.id}] {e.title} ({e.start_time} - {e.end_time})" for e in events])

@mcp.tool()
def create_note(content: str) -> str:
    """Create a new note and store it."""
    session = next(get_session())
    note = Note(content=content)
    session.add(note)
    session.commit()
    session.refresh(note)
    return f"Note created with id: {note.id}"

@mcp.tool()
def search_notes(query: str) -> str:
    """
    Search for notes.
    In a full production environment, this would compute the query embedding
    using google-genai and use AlloyDB pgvector (`order_by(Note.embedding.l2_distance(vec))`)
    to return semantically similar notes.
    For this boilerplate, we'll do a simple fallback text match.
    """
    session = next(get_session())
    # Placeholder for actual vector search:
    notes = session.exec(select(Note)).all()
    results = [n for n in notes if query.lower() in n.content.lower()]
    if not results:
        results = notes # return all if no direct match just as a fallback
    if not results:
        return "No notes found."
    return "\n".join([f"[{n.id}] {n.content}" for n in results])

if __name__ == "__main__":
    # Start the standard Stdio MCP server
    mcp.run()
