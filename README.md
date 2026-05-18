## Project Title

QR Code Generator — Desktop Application

---

## Research Problem

How can users quickly generate different types of QR codes through a simple desktop application without relying on online websites or external services? Many users need a fast and convenient way to create QR codes for websites, emails, phone numbers, and WiFi connections, but existing solutions are often filled with advertisements, require internet access, or have limited customization features. This project solves that problem by providing a clean and interactive desktop-based QR code generator.

---

## Motivation

This project is important because QR codes are widely used in modern communication, marketing, networking, and digital sharing. By creating a desktop application that instantly generates QR codes while the user types, the system improves speed, accessibility, and usability. The project also demonstrates how graphical user interfaces and Python libraries can be combined to create practical real-world software applications.

---

## Control Flow

1. User opens the QR Code Generator desktop application
2. User selects the QR code type

   * Text
   * Website
   * Email
   * Phone
   * WiFi
3. User enters text or data into the input field
4. QR code is automatically generated in real time while typing
5. User may press Enter to save the generated content into the History section
6. User can switch between Dark Mode and Light Mode using the theme icon
7. Generated QR code is displayed instantly on the screen
8. User may continue generating new QR codes or close the application

---

## Implementation Strategy

### Code Structure

| File            | Description                                          |
| --------------- | ---------------------------------------------------- |
| main.py         | Starts and launches the desktop application          |
| main_window.py  | Main graphical user interface and application layout |
| qr_generator.py | QR code generation and formatting logic              |
| qr_code.png     | Generated QR image file                              |
| assets          | Stores generated images and future resources         |

### Modules & Logic

* **PySide6** — Desktop graphical user interface framework
* **Python** — Main programming language for application logic
* **qrcode** — QR code generation library
* **Pillow (PIL)** — Image handling and QR image processing
* **Qt Widgets** — Interface elements such as buttons, labels, layouts, and dropdown menus

### Key Features

* Real-time QR code generation while typing
* Multiple QR code types:

  * Text
  * Website
  * Email
  * Phone Number
  * WiFi
* Dark Mode and Light Mode switching
* QR generation history system
* Interactive and responsive desktop interface
* Automatic QR preview display
* Clean beginner-friendly project structure
