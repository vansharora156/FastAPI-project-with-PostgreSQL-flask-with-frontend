<div align="center">
  <h1>🎓 LMS Student Management System</h1>
  <p>A high-performance, premium full-stack application for managing student records.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python Badge"/>
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask Badge"/>
  <img src="https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL Badge"/>
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5 Badge"/>
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3 Badge"/>
</div>

---

## 📸 Snapshot
Here is a look at the beautiful and modern UI of the platform:

![Frontend Screenshot](screenshot.png)

*(Note: Please ensure the image is saved as `screenshot.png` in the root folder before pushing to GitHub!)*

---

## 🌟 Features

- **🚀 Full CRUD Operations**: Seamlessly Create, Read, Update, and Delete student profiles.
- **🛡️ Soft Delete Mechanism**: Records are archived without permanent deletion, ensuring data safety and audit trails.
- **🔍 Advanced Search & Filter**: Instantly locate students by their full name, email, or specific department.
- **🎨 Premium UI/UX**: Designed with a sleek Dark Mode and Glassmorphism effects for a top-tier visual experience.
- **📄 Pagination Handling**: Capable of efficiently displaying large datasets without sluggish load times.
- **✅ Robust Validation**: Implements both client-side constraints and server-side model validation using **Pydantic**.

---

## 🛠️ Technology Stack

| Component      | Technology Used           |
|----------------|---------------------------|
| **Backend**    | Flask                     |
| **Database**   | PostgreSQL                |
| **ORM**        | Flask-SQLAlchemy          |
| **Validation** | Pydantic                  |
| **Frontend**   | Jinja2 Templates          |
| **Styling**    | Vanilla CSS               |

---

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

Ensure you have the following installed:
- [Python 3.8+](https://www.python.org/)
- [PostgreSQL](https://www.postgresql.org/) (running locally or a remote URI)

### 📥 Installation & Setup

**1. Clone the repository**
```bash
git clone https://github.com/vansharora156/FastAPI-project-with-PostgreSQL-flask-with-frontend.git
cd FastAPI-project-with-PostgreSQL-flask-with-frontend
```

**2. Configure the Database**  
Ensure your PostgreSQL service is running and create a database named `lms_db`.

**3. Install Dependencies**  
```bash
pip install -r requirements.txt
```

**4. Set up Environment Variables**  
Update the `.env` file in the root directory with your PostgreSQL connection URL and a strong Secret Key:
```env
DATABASE_URL=postgresql://username:password@localhost:5432/lms_db
SECRET_KEY=your_super_secret_key_here
```

**5. Run the Application**  
Start the Flask development server:
```bash
python app.py
```

Finally, open your browser and navigate to: **[http://localhost:5000](http://localhost:5000)**

---

## 🗄️ Database Structure

The key entity in this application is the **Student** model, which securely holds:
- `id`: Primary key for the record
- `full_name`: Name of the student
- `email`: Unique email identifier
- `department`: E.g., Engineering, Arts, Business
- `age`: Age bracket (validated between 15-100)
- `is_deleted`: Boolean flag indicating if the record is actively visible
- `created_at` / `updated_at`: Timestamps for record lifecycle tracking

Upon initialization, SQLAlchemy automatically processes these models and instantiates tables in the PostgreSQL database if they do not yet exist.

---

## 🤝 Contributing

Contributions are what make the open-source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1. **Fork the Project**
2. **Create your Feature Branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your Changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the Branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

---

<div align="center">
  <i>Developed with ❤️ using Flask & Python</i>
</div>
