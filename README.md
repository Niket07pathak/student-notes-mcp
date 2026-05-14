# Student Notes MCP Server

A small Model Context Protocol (MCP) server for saving, searching, reading, deleting, and summarizing student notes.

## What It Does

This project stores notes in a local `notes.json` file and exposes them through an MCP server named `student-notes`.

Available MCP tools:

- `add_notes(title, content)` - add a new note.
- `search_notes(query)` - search note titles and content.
- `read_notes(note_id)` - read one note by ID.
- `delete_note(note_id)` - delete one note by ID.

It also includes:

- Resource: `notes://all` to list all saved notes.
- Prompt: `summarize_notes(topic)` to generate a summary prompt for notes on a topic.

## Files

- `server.py` - main MCP server code.
- `notes.json` - local JSON file used as the notes database.

## Run

Activate your Python environment, then run:

```bash
python server.py
```

The server uses `FastMCP` from the `mcp` package.

