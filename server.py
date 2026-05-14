from pathlib import Path
import json
from typing import Dict, Any
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("student-notes")

DB_Path = Path("notes.json")


def load_notes() -> list[dict[str, Any]]:
    if DB_Path.exists():
        with open(DB_Path, "r") as f:
            return json.load(f)
    return []


def save_notes(notes: list[dict[str, Any]]) -> None:
    DB_Path.write_text(json.dumps(notes, indent=2))


@mcp.tool()
def add_notes(title: str, content: str) -> dict:
    """
    Add a new note with the given title and content.
    Use this tool to create a new note. The title should be a brief summary of the note, and the content should contain the detailed information.
    """
    notes = load_notes()
    note = {"id": len(notes) + 1, "title": title.strip(), "content": content.strip()}
    if not note["title"]:
        return {"success": False, "message": "Title cannot be empty."}
    if not note["content"]:
        return {"success": False, "message": "Content cannot be empty."}
    notes.append(note)
    save_notes(notes)
    return {"success": True, "note": note}


@mcp.tool()
def search_notes(query: str) -> dict:
    """
    Search for notes that contain the given query in their title or content.
    Use this tool to find notes that are relevant to a specific topic or keyword. The query can be a single word or a phrase, and it will match any note that contains it in the title or content.
    """
    notes = load_notes()
    q = query.strip().lower()

    matches = [
        note
        for note in notes
        if q in note["title"].lower() or q in note["content"].lower()
    ]
    return {"success": True, "count": len(matches), "matches": matches}


@mcp.tool()
def read_notes(note_id: int) -> dict:
    """
    Read the content of a note by its ID.
    Use this tool to access the full content of a specific note. You can provide the ID of the note you want to read, and it will return the title and content of that note.
    """
    notes = load_notes()
    for note in notes:
        if note["id"] == note_id:
            return {"success": True, "note": note}
    return {"success": False, "error": f"No note found with ID {note_id}."}


@mcp.tool()
def delete_note(note_id: int) -> dict:
    """
    Delete a note by its ID.
    """
    notes = load_notes()
    for i, note in enumerate(notes):
        if note["id"] == note_id:
            del notes[i]
            save_notes(notes)
            return {
                "success": True,
                "message": f"Note with ID {note_id} has been deleted.",
            }
    return {"success": False, "error": f"No note found with ID {note_id}."}


@mcp.resource("notes://all")
def all_notes() -> str:
    """
    Get a list of all notes in the system.
    """
    notes = load_notes()
    if not notes:
        return "No notes available."

    return "\n\n".join(
        f"Note ID: {note['id']}\nTitle: {note['title']}\nContent: {note['content']}"
        for note in notes
    )


@mcp.prompt()
def summarize_notes(topic: str) -> str:
    """
    Reusable Pompt for summarizing notes on a specific topic.
    """
    return f"""
    Summarize my saved notes related to: {topic}

    Return:
    1. Short summary
    2. Key concepts
    3. Things I should review
    4. 3 interview-style questions
    """


if __name__ == "__main__":
    mcp.run()
