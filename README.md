# 🧠 Brain Tumor Detection System using Deep Learning

A Deep Learning-based Brain Tumor Detection Web Application built using **CNN with Transfer Learning (VGG16)** and deployed using **Flask**.  
This project detects brain tumors from MRI scan images and provides prediction results through a user-friendly web interface.

---

# 📌 Project Overview

This project uses a **pretrained VGG16 Convolutional Neural Network** model with **Transfer Learning** techniques for accurate brain tumor classification from MRI images.

The system was developed and deployed using two different approaches:

## ✅ Method 1: Google Colab Deployment
- Backend developed and executed in Google Colab
- Flask server exposed using **AuthToken / Ngrok**
- HTML frontend connected directly with Colab backend

## ✅ Method 2: VS Code Local Flask Deployment
- Complete Flask backend developed locally in VS Code
- Integrated trained `.h5` model
- Local web deployment using Flask server

The frontend interface is created using:
- HTML
- Inline CSS (written directly inside HTML)

---

# 🚀 Features

- Brain MRI tumor detection
- Deep Learning based classification
- CNN architecture with Transfer Learning
- Pretrained VGG16 model
- Flask backend integration
- Image upload support
- Web-based prediction interface
- Dual deployment methods
- Dataset included in repository

---

# 🧠 Deep Learning Architecture

## Model Used
- **VGG16 (Pretrained Model)**

## Technique
- **Transfer Learning**

Instead of training the CNN from scratch, Transfer Learning was used to improve:
- Accuracy
- Training speed
- Performance on limited dataset

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Core Programming |
| Flask | Backend Framework |
| TensorFlow / Keras | Deep Learning |
| CNN | Image Classification |
| VGG16 | Pretrained Model |
| HTML | Frontend |
| CSS | Styling |
| Google Colab | Cloud Deployment |
| VS Code | Local Development |

---

# 📊 Dataset

The dataset used for training and testing the model is included in this repository.

Dataset contains:
- Brain MRI images
- Tumor and Non-Tumor classes

---

# ⚙️ Installation & Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/brain-tumor-detection.git
cd brain-tumor-detection
```

---

## 2️⃣ Install Dependencies

Install all the required Python libraries using:

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Run Flask Application

Start the Flask server by running:

```bash
python app.py
```

After running the application, open your browser and visit:

```bash
http://127.0.0.1:5000/
```

---

# 🌐 Deployment Methods

## ✅ Google Colab Deployment

This project was also deployed using **Google Colab**.

### Deployment Process
- Flask backend server was executed inside Google Colab
- Public access URL generated using **Ngrok/AuthToken**
- HTML frontend connected directly with the Colab backend

### Advantages
- No local GPU requirement
- Easy cloud-based execution
- Accessible from anywhere

---

## ✅ VS Code Local Deployment

The project was also developed and deployed locally using **VS Code**.

### Deployment Process
- Flask backend developed locally
- Trained `model.h5` integrated with Flask
- Application executed on localhost server

### Advantages
- Faster local testing
- Easy debugging
- Better project management

---

# 🖥️ Frontend

The frontend interface was developed using:
- HTML
- Inline CSS styling inside the HTML file

### Features
- MRI image upload functionality
- Instant tumor prediction results
- User-friendly web interface

---

# 📈 Future Improvements

- Multi-class tumor classification
- Improved UI/UX design
- Better model accuracy
- Real-time hospital integration
- Cloud deployment using Heroku/AWS

---

# 👩‍💻 Author

Developed by **Warrisha Zahrah**

---

# 📜 License

This project is developed for educational and research purposes.