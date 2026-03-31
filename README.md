# 📊 Online Exam Result Processing System

A modern, interactive analytics dashboard for processing and visualizing online examination results with advanced data analytics and beautiful visualizations.

## ✨ Features

### 🎨 Dual Theme Support
- **Dark Mode**: Modern tech-themed design with neon accents (#00d9ff cyan, #b19cd9 purple)
- **Light Mode**: Clean professional design with blue gradients (#0066cc blue, #6a5acd purple)
- Seamless theme switching with real-time updates

### 📈 Advanced Analytics
- **Pass/Fail Distribution**: Pie chart with percentages
- **Score Distribution**: Histogram with density curve overlay
- **Subject-wise Performance**: Multi-subject box plots for statistical analysis
- **Score Trends**: Scatter plot with polynomial trend line
- **Top Performers Ranking**: Medal-based leaderboard (🥇🥈🥉)
- **At-Risk Student Identification**: Automatic flagging of students averaging below 40%

### 🔍 Interactive Filtering
- Filter by Department (CSE, ECE, MECH, CIVIL, IT)
- Filter by Year (1st, 2nd, 3rd, 4th)
- Filter by Subject (Maths, Science, English, History, Language)
- Real-time data updates based on selections

### 📊 KPI Cards
- Total Students
- Average Score
- Pass Rate
- At-Risk Students
- All cards with gradient backgrounds and hover effects

### 📋 Enhanced Data Table
- **Light Mode**: Custom HTML table with gradients, shadows, hover effects
- **Dark Mode**: Native Streamlit styling
- Color-coded scores (Red < 40, Green ≥ 80)
- Sticky header for easy scrolling
- Responsive design

### 🎯 Responsive Design
- Adapts to different screen sizes
- Dynamic chart sizing based on data volume
- Optimized for both desktop and tablet viewing

## 🛠️ Prerequisites

- Python 3.8 or higher
- MySQL Server 5.7 or higher
- Git (optional, for cloning)

## 📦 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Online_Exam_Result_Processing_System
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
```

### 3. Activate Virtual Environment
**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🗄️ Database Setup

### 1. Create MySQL Database
```sql
CREATE DATABASE online_exam_system;
USE online_exam_system;

CREATE TABLE Students (
    StudentID INT PRIMARY KEY,
    Name VARCHAR(100),
    Department VARCHAR(50),
    Year INT
);

CREATE TABLE Subjects (
    SubjectID INT PRIMARY KEY AUTO_INCREMENT,
    SubjectName VARCHAR(100)
);

CREATE TABLE Results (
    ResultID INT PRIMARY KEY AUTO_INCREMENT,
    StudentID INT,
    SubjectID INT,
    Score INT,
    Grade VARCHAR(10),
    FOREIGN KEY (StudentID) REFERENCES Students(StudentID),
    FOREIGN KEY (SubjectID) REFERENCES Subjects(SubjectID)
);
```

### 2. Configure Database Credentials
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

Edit `.env` file with your MySQL credentials:
```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password_here
DB_NAME=online_exam_system
```

⚠️ **Important**: Never commit `.env` file to version control!

### 3. Load Sample Data
Place your student marks CSV file in the project root as `Simple 100 Student Marks.csv`, then run:
```bash
python etl_load_data.py
```

**Expected CSV Format:**
```csv
student_name,maths,science,english,history,language
John Doe,85,78,92,88,75
Jane Smith,76,82,68,79,84
...
```

## 🚀 Running the Application

### Start the Dashboard
```bash
streamlit run dashboard.py
```

The dashboard will open automatically in your default browser at `http://localhost:8501`

### Test Database Connection
```bash
python db_connect.py
```

## 📁 Project Structure

```
Online_Exam_Result_Processing_System/
│
├── .env                          # Environment variables (DO NOT COMMIT)
├── .env.example                  # Environment template
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
├── README.md                     # Project documentation
│
├── dashboard.py                  # Main Streamlit dashboard
├── db_connect.py                 # Database connection test
├── etl_load_data.py             # ETL script for data loading
│
├── Simple 100 Student Marks.csv  # Sample data (100 students, 5 subjects)
│
└── .venv/                        # Virtual environment (auto-generated)
```

## 🎨 Dashboard Components

### Sidebar
- **Theme Toggle**: Switch between Dark and Light modes
- **Department Filter**: CSE, ECE, MECH, CIVIL, IT
- **Year Filter**: 1st Year to 4th Year
- **Subject Filter**: Maths, Science, English, History, Language

### Main Dashboard
1. **Header Section**: Title and subtitle with gradient effects
2. **KPI Cards Row**: 4 key metrics with real-time calculations
3. **Charts Section** (2x2 Grid):
   - Top Left: Pass/Fail Pie Chart
   - Top Right: Score Distribution Histogram with Density Curve
   - Bottom Left: Score vs Student Scatter Plot with Trend Line
   - Bottom Right: Subject-wise Box Plots
4. **Top Performers**: Ranked list with medals
5. **Detailed Results Table**: Sortable, filterable data view
6. **Footer**: Timestamp and branding

## 🔐 Security Features

✅ Database credentials stored in `.env` file  
✅ `.env` excluded from Git via `.gitignore`  
✅ Environment variable validation  
✅ SQL injection prevention through parameterized queries  
✅ Secure connection handling  

## 🎯 Key Insights Generated

- **Pass Rate Analysis**: Percentage of students passing (≥40)
- **At-Risk Students**: Students averaging below 40%
- **Subject Performance**: Statistical distribution per subject
- **Top Performers**: Highest scoring students
- **Score Trends**: Overall performance patterns

## 🐛 Troubleshooting

### Database Connection Error
```
mysql.connector.errors.ProgrammingError: Access denied
```
**Solution**: Check `.env` file credentials match your MySQL setup

### Module Not Found
```
ModuleNotFoundError: No module named 'streamlit'
```
**Solution**: Ensure virtual environment is activated and run `pip install -r requirements.txt`

### Empty Dashboard
**Solution**: Run `python etl_load_data.py` to load sample data into database

### Theme Not Switching
**Solution**: Refresh browser page (Ctrl+F5) or clear Streamlit cache

## 📊 Data Requirements

- Minimum 1 student record required
- Supports multiple departments and years
- Scores range: 0-100
- Grades: FAIL (< 40), PASS (40-59), CREDIT (60-74), DISTINCTION (75-89), HIGH DISTINCTION (≥90)

## 🚀 Performance Optimization

- Database connection caching
- Efficient DataFrame operations with pandas
- Matplotlib figure optimization
- Minimal re-renders with Streamlit caching
- Responsive chart sizing based on data volume

## 📝 License

This project is created for educational purposes.

## 👥 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📧 Support

For issues or questions, please open an issue in the repository.

## 🙏 Acknowledgments

- Built with Streamlit
- Visualizations powered by Matplotlib
- Database: MySQL
- Theme inspiration: Modern tech dashboards

---

**Made with ❤️ for Education Analytics**
