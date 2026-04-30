# 🚨 AEGIS – Intelligent SOS Validation System

## 📌 Overview

AEGIS is a real-time SOS validation system designed to **detect fake, repeated, or suspicious emergency alerts** using behavioral and location-based intelligence.

Unlike traditional emergency systems that blindly forward alerts, AEGIS introduces a **smart validation layer** that analyzes user behavior, GPS patterns, and multi-user correlation before classifying alerts.

---

## 🚨 Problem Statement

Emergency response systems (police, airports, helplines) often face:

* 🚫 Fake SOS alerts
* 🔁 Repeated/spam alerts
* 📍 Manipulated or unreliable location data
* ⏱️ Wasted response resources

Most existing systems **lack real-time validation**, leading to inefficiency and delayed response for genuine emergencies.

---

## 💡 Solution

AEGIS acts as an **intelligent filtering system** that evaluates SOS alerts in real-time using:

* 📍 Live GPS tracking
* 🧠 Behavioral pattern analysis
* 🔄 Movement anomaly detection
* 👥 Multi-user validation

---

## ⚙️ Key Features

### 📍 Real-Time Location Detection

* Automatically captures user location via browser GPS
* Eliminates manual input errors

### 🔁 Spam & Frequency Detection

* Flags users sending too many alerts in short time

### 📌 Same Location Analysis

* Detects repeated alerts from identical coordinates

### 🔄 Movement Anomaly Detection

* Identifies unrealistic location jumps

### 👥 Multi-User Validation (Unique Feature ⭐)

* If multiple users report from same location → increases trust
* Reduces false positives

### 🧠 Behavior Classification

Each alert is categorized as:

* Stable
* Repeated
* Erratic

### ⚠️ Risk Scoring System

Alerts are classified into:

* ✅ **GENUINE**
* ⚠️ **SUSPICIOUS**
* 🚫 **HIGHLY SUSPICIOUS**

### 📊 Interactive Dashboard

* Real-time alert monitoring
* User-wise and status-wise analytics
* Visual charts for quick insights

---

## 🏗️ Tech Stack

* **Frontend + Backend:** Streamlit
* **Language:** Python
* **Libraries:**

  * streamlit
  * pandas
  * streamlit-javascript
  * math, time

---

## ▶️ How to Run

### 1. Clone the repository

```
git clone https://github.com/yourusername/aegis-sos-system.git
cd aegis-sos-system
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the application

```
streamlit run app.py
```

### 4. Open in browser

```
http://localhost:8501
```

---

## 🧪 How It Works

1. User clicks **Send SOS**
2. System captures:

   * User ID
   * Live GPS location
3. Validation engine checks:

   * Alert frequency
   * Location repetition
   * Movement consistency
   * Nearby user confirmations
4. Generates:

   * Risk score
   * Behavior label
   * Alert classification

---

## 📊 Sample Output

| User | Location | Score | Status            | Behavior |
| ---- | -------- | ----- | ----------------- | -------- |
| U1   | GPS      | 10    | Genuine           | Stable   |
| U1   | GPS      | 65    | Suspicious        | Repeated |
| U2   | GPS      | 85    | Highly Suspicious | Erratic  |

---

## 🚀 Innovation / What Makes It Unique

* ✅ Combines **behavior + location intelligence**
* ✅ Introduces **multi-user validation (rare in existing systems)**
* ✅ Works as a **pre-dispatch filtering layer**
* ✅ Designed for **real-world emergency infrastructure**

---

## 🎯 Use Cases

* 🚓 Police emergency response systems
* ✈️ Airport security monitoring
* 📞 Emergency call centers
* 🏫 Campus safety systems

---

## 🔮 Future Enhancements

* 🗺️ Live map visualization (heatmaps)
* 🤖 AI/ML-based anomaly detection
* 📡 Integration with telecom/GPS infrastructure
* 🔐 Secure alert authentication

---

## 👨‍💻 Team / Hackathon Info

Built as part of a hackathon to demonstrate **intelligent emergency alert validation systems**.

---

## 📄 License

This project is for educational and demonstration purposes.
