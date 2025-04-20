# Personalized CBT Memory Agent

![LangGraph](https://img.shields.io/badge/LangGraph-0.2-green)
![SQLite](https://img.shields.io/badge/Memory-SQLite-blue)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama3-purple)

A memory-augmented LangGraph agent that tracks cognitive distortion patterns, technique effectiveness, and mood trajectory **across multiple CBT sessions**. Unlike stateless chatbots, this system builds a longitudinal user model stored in SQLite — personalizing technique selection based on what has worked for each specific user.

## Key Innovation

Current mental health AI is almost entirely **stateless** — each session starts fresh. Real CBT requires:
- Tracking which distortions appear repeatedly (identifying core beliefs)
- Knowing which techniques worked vs didn't for this person
- Building on prior sessions' homework and progress

This agent addresses that gap with a persistent memory layer.

## Architecture

```
[session_opener] ← memory retrieval (last 5 sessions)
      ↓
[distortion_checker] → detect current distortions
      ↓
[technique_selector] ← effectiveness history from memory
      ↓
[homework_assigner] → personalized between-session tasks
      ↓
[session_closer] → save to SQLite, update mood trajectory
```

## Privacy

All session data stored **locally** in SQLite. No cloud storage. User controls their data.
