# Business case

A service business needs to show available slots, confirm one booking per slot and allow cancellation without manual scheduling.

SQLite unique-slot constraint prevents concurrent double booking. Fixed synthetic slots and rule-based chat; no live LLM, Google Calendar, WhatsApp, reminders, rescheduling or customer authentication. Cancellation uses an unguessable bearer code. Local demo only.
