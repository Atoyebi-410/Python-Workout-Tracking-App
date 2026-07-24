# 🏋️ Workout Tracker

A Python application that tracks workouts using **natural language input**, calculates exercise statistics through the **Nutritionix API**, and automatically logs the results to a **Google Sheet** using the **Sheety API**.

Instead of manually recording workouts, simply describe what you did in plain English, and the application handles the rest.

---

## 📌 Features

- 💬 Accepts natural language workout descriptions
- 🧠 Uses the Nutritionix Exercise API to interpret exercises
- 🔥 Calculates exercise duration and calories burned
- 📅 Automatically records the current date and time
- 📊 Saves workout history directly to Google Sheets
- 🔒 Stores API credentials securely using environment variables

---

## 📷 Screenshot


![Screenshot]("screenshot.png")

---

## 🛠 Built With

- Python 3
- Requests
- Python Dotenv
- Nutritionix API
- Sheety API
- Google Sheets

---

## 📂 Project Structure

```
Workout-Tracker/
│
├── main.py
├── .env
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/Atoyebi-410/Python-Workout-Tracking-App.git
```

### Navigate into the project

```bash
cd Python-Workout-Tracking-App
```

### Install dependencies

```bash
pip install requests python-dotenv
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root and add the following variables:

```text
APP_ID=your_nutritionix_app_id
API_KEY=your_nutritionix_api_key

SHEETY_ENDPOINT=your_sheety_endpoint
SHEETY_USERNAME=your_sheety_username
SHEETY_PASSWORD=your_sheety_password
```

---

## ▶️ Run the Application

```bash
python main.py
```

---

## 🎮 How It Works

1. Run the application.
2. Enter a description of your workout.

Example:

```
Tell me which exercises you did today:

I ran for 30 minutes and cycled for 20 minutes.
```

3. The application sends your workout description to the Nutritionix API.
4. The API identifies each exercise and estimates:

- Exercise name
- Duration
- Calories burned

5. The workout is automatically added to your Google Sheet through the Sheety API.

---

## 📊 Example Google Sheet

| Date | Time | Exercise | Duration | Calories |
|------|------|----------|----------|----------|
| 15/07/2026 | 18:25 | Running | 30 | 321 |
| 15/07/2026 | 18:25 | Cycling | 20 | 198 |

---

## 🌐 APIs Used

### Nutritionix API

Used for:

- Natural language exercise recognition
- Calories burned estimation
- Exercise duration detection

### Sheety API

Used for:

- Writing workout data to Google Sheets
- Creating a simple cloud-based workout log

---

## 💡 What I Learned

This project helped me practice:

- Working with REST APIs
- Sending authenticated HTTP requests
- Handling JSON responses
- Using environment variables securely
- Reading secret values with `python-dotenv`
- Automating Google Sheets
- Working with date and time in Python
- Building real-world automation scripts

---

## 🔮 Planned Improvements

Future versions may include:

- 🖥 Graphical user interface (Tkinter or CustomTkinter)
- 📈 Weekly and monthly workout statistics
- 📊 Charts for calories burned
- 🏃 Personal profile settings
- ⚖ Automatic BMI calculation
- 📱 Telegram or WhatsApp workout logging
- 📅 Daily workout reminders
- ☁ Database integration (SQLite or PostgreSQL)
- 🌐 Web version using Flask or FastAPI

---

## 🏗 Future Refactoring Ideas

Potential improvements include:

- Better API error handling
- Retry failed network requests
- Validate user input before making API calls
- Move configuration values into a dedicated config file
- Add logging for debugging
- Add unit tests

---

## 📅 Learning Journey

This project was built as **Day 39** of the **100 Days of Code: The Complete Python Pro Bootcamp** by Dr. Angela Yu.

The objective was to learn how to integrate multiple APIs, securely manage API credentials, and automate data entry into Google Sheets using Python.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

## 📜 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

**Olanrewaju Ibrahim**

If you found this project useful, please consider giving it a ⭐ on GitHub.