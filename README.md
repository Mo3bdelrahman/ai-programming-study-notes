# Programming & AI study notes (2nd year, Part One)

Simple study notes made from the *Programming and Artificial Intelligence* textbook (Egyptian Baccalaureate, 2nd year, Part One).

**Live site:** https://mo3bdelrahman.github.io/ai-programming-study-notes/

| Page | Unit |
|---|---|
| [index.html](index.html) | Home page |
| [unit1-it-and-society-notes.html](unit1-it-and-society-notes.html) | Unit 1: Information Technology and Society notes (lessons 1-1 to 1-4) |
| [unit1-qa.html](unit1-qa.html) | Unit 1: 66 questions & answers, English + Arabic |
| [unit2-cybersecurity-notes.html](unit2-cybersecurity-notes.html) | Unit 2: Cybersecurity notes (lessons 2-1 to 2-3) |
| [unit2-qa.html](unit2-qa.html) | Unit 2: 58 questions & answers, English + Arabic |
| [unit3-web-applications-notes.html](unit3-web-applications-notes.html) | Unit 3: Web Applications notes (lessons 3-1 to 3-3) |
| [unit3-qa.html](unit3-qa.html) | Unit 3: 44 questions & answers, English + Arabic |
| [unit4-web-media-design-notes.html](unit4-web-media-design-notes.html) | Unit 4: Web and Media Design notes (lessons 4-1 to 4-4) |
| [unit4-qa.html](unit4-qa.html) | Unit 4: 67 questions & answers, English + Arabic |

The Q&A pages cover every point of each unit plus the book's exercises. Each question is shown in English and Arabic; tap to reveal the answer. Buttons switch language (both / English / Arabic), show only VIP questions, or open/hide all answers.

Each notes page has: short simple sentences, **VIP** flags on exam points, diagrams, a conclusion after every part, Arabic notes for hard ideas, memory tricks, self-check questions, and an English–Arabic glossary at the end.

## Editing

The pages are generated. Edit the files in `source/`, then rebuild:

```
python3 source/build.py
```

- `source/style.css`: shared look
- `source/u1.body.html`, `source/u2.body.html`, `source/u3.body.html`, `source/u4.body.html`, `source/index.body.html`: page content
- `source/qa_u1.py`, `source/qa_u2.py`, `source/qa_u3.py`, `source/qa_u4.py`: Q&A content (English + Arabic); `source/qa_render.py` builds the Q&A pages
- `source/build.py`: glossaries + build step
- `source/imgs.json`: embedded diagrams

The grey diagrams are taken from the textbook (© Ministry of Education and Technical Education, Egypt). The colour drawings were made for these notes.
