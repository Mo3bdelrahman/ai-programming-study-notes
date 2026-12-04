# Programming & AI study notes (2nd year, Part One)

Simple study notes made from the *Programming and Artificial Intelligence* textbook (Egyptian Baccalaureate, 2nd year, Part One).

**Live site:** https://mo3bdelrahman.github.io/ai-programming-study-notes/

| Page | Unit |
|---|---|
| [unit2-cybersecurity-notes.html](unit2-cybersecurity-notes.html) | Unit 2: Cybersecurity (lessons 2-1 to 2-3) |
| [unit3-web-applications-notes.html](unit3-web-applications-notes.html) | Unit 3: Web Applications (lessons 3-1 to 3-3) |

Each page has: short simple sentences, **VIP** flags on exam points, diagrams, a conclusion after every part, Arabic notes for hard ideas, memory tricks, self-check questions, and an English–Arabic glossary at the end.

## Editing

The pages are generated. Edit the files in `source/`, then rebuild:

```
python3 source/build.py
```

- `source/style.css`: shared look
- `source/u2.body.html`, `source/u3.body.html`, `source/index.body.html`: page content
- `source/build.py`: glossaries + build step
- `source/imgs.json`: embedded diagrams

The grey diagrams are taken from the textbook (© Ministry of Education and Technical Education, Egypt). The colour drawings were made for these notes.
