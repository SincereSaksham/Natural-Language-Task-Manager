# 📝 Smart Task Board

A dynamic and responsive task manager powered by Flask, OpenAI, and Bootstrap. It uses natural language input to intelligently extract task details like assignee, due date, and priority — making your to-do list smarter and more intuitive.

---

## 🚀 Features

- ✨ **Natural Language Parser**  
  Type tasks like:  
  `Finish landing page Aman by 11pm 20th June P1`  
  and the app will extract:  
  - **Title** → `Finish landing page`  
  - **Assignee** → `Aman`  
  - **Due Date** → `20th June 11pm`  
  - **Priority** → `P1`  

- ✅ **Mark Complete**  
  Tasks marked as complete get green text with strikethrough.

- ✍️ **Inline Editing**  
  Edit title, assignee, date, and priority directly in the table.

- 💾 **Save Edits**  
  Each row has a "💾" button to persist changes.

- 🗑️ **Delete Task**  
  Remove tasks with one click.

- 📱 **Mobile Responsive**  
  Table shrinks gracefully on smaller screens.

- ⚡ **Spinner Loader**  
  A loading spinner shows on all API interactions.

---

## 📦 Tech Stack

- **Backend**: Flask + Flask-SQLAlchemy  
- **Frontend**: HTML, Bootstrap 5  
- **AI**: OpenAI GPT-3.5 (for task parsing)  
- **Database**: SQLite (via SQLAlchemy)

---

## 🧠 Smart Parsing Logic

OpenAI API is used to convert natural language task input into structured data.  
However, due to potential hallucinations, we **manually override priority** if the string does **not** contain `P1`, `P2`, `P3`, or `P4` — defaulting to `P3`.

---

## 📂 Project Structure
```
    project/
    │
    ├── app.py             # Main Flask app with API routes
    ├── parser.py          # Natural language task extractor using OpenAI
    ├── models.py          # Task model with SQLAlchemy
    ├── templates/
    │ └── index.html        # Main frontend page
    ├── static/
    │ └── style.css         # Custom CSS styles
    ├── requirements.txt    # Python dependencies
    └── .env                # Contains OPENAI_API_KEY
```

---

## ▶️ How to Run

1. **Install requirements**  
   ```bash
   pip install -r requirements.txt
   ```
   
2. Add your OpenAI API Key
   ```
    OPENAI_API_KEY=your_key_here
   ```

3. Start the app
   ```
   python app.py
   ```

4. Visit: http://localhost:5000

---

# 🧪 Example Inputs
| Input Text                                    | Result                     |
| --------------------------------------------- | -------------------------- |
| `Update resume Saksham by Sunday 7pm P2`      | Saksham, Sunday 7pm, P2    |
| `Call Ria regarding meeting tomorrow evening` | Ria, tomorrow evening, P3  |
| `Deploy new model Pranav 18th June 11am P1`   | Pranav, 18th June 11am, P1 |


---

# 👨‍💻 Author
- Saksham
- Made with ❤️ using Flask + OpenAI
