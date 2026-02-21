# 🍽️ AI Restaurant Booking Agent

An intelligent **multi-agent AI system** that automates restaurant booking based on:

* User preferences (cuisine, people, time)
* Weather conditions
* Location

Built using **CrewAI, OpenAI, and Streamlit**, this project demonstrates real-world **Agentic AI architecture**.

---

## 🚀 Features

* 🤖 Multi-agent collaboration (CrewAI)
* 🌦️ Weather-aware recommendations
* 📍 Location-based restaurant suggestions
* 🍴 Smart restaurant selection (indoor/outdoor)
* 🪑 Automated table booking
* 💬 ChatGPT-like UI (Streamlit)

---

## 🧠 Architecture

User Input → AI Agent → Tools → Decision → Booking

### Flow:

1. Extract user preferences
2. Fetch weather data
3. Suggest dining type (Indoor/Outdoor)
4. Find restaurants
5. Book best option

---

## 🛠️ Tech Stack

* **CrewAI** – Multi-agent orchestration
* **OpenAI (gpt-4o-mini)** – LLM reasoning
* **Streamlit** – UI
* **Python** – Backend
* **LiteLLM** – Model routing

---

## 📂 Project Structure

```
ai-restaurant-booking-agent/
│
├── agents/
│   ├── booking_agent.py
│
├── tasks/
│   ├── booking_task.py
│
├── tools/
│   ├── restaurant_tool.py
│   ├── weather_tool.py
│   ├── booking_tool.py
│
├── crew.py
├── main.py
├── restaurant_booking_app.py
├── requirements.txt
└── .env
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/ai-restaurant-booking-agent.git
cd ai-restaurant-booking-agent
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add Environment Variables

Create `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Run the App

### 🔹 CLI Mode

```bash
python main.py
```

---

### 🔹 Streamlit UI

```bash
streamlit run restaurant_booking_app.py
```

---

## 💡 Example Input

```
Book a table for 2 people for Italian dinner tonight in Bangalore
```

---

## ✅ Example Output

```
Booking confirmed at Italian Bistro for 2 people at 19:00
```

---

## 🔥 Key Learnings

* Agent vs Agentic AI design
* Tool usage in LLM systems
* Multi-step reasoning workflows
* Cost & token optimization
* Real-world AI system design

---

## 🚧 Future Improvements

* Integrate Google Places API
* Add real booking APIs
* Add user authentication
* Store booking history
* Deploy on Streamlit Cloud

---

## 🤝 Contributing

Pull requests are welcome! Feel free to improve the system.

---

## 📜 License

MIT License

---

## 👨‍💻 Author

Built by Dilkhush 🚀
