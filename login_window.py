# login_window.py
"""
Login window for Pakistani Academic Management System
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox, QFrame,
                             QComboBox, QCheckBox, QGridLayout)
from PyQt5.QtCore import Qt, pyqtSignal, QTimer, QPropertyAnimation, QEasingCurve, QPoint
from PyQt5.QtGui import QFont, QPixmap, QIcon, QPalette, QColor, QLinearGradient
import hashlib

class LoginWindow(QWidget):
    """Login window with modern UI"""
    
    login_successful = pyqtSignal(dict)  # Signal emitted on successful login
    
    def __init__(self, db_handler):
        super().__init__()
        self.db_handler = db_handler
        self.attempts = 0
        self.max_attempts = 3
        self.init_ui()
        
    def init_ui(self):
        """Initialize the UI"""
        self.setWindowTitle("Pakistani Academic Management System - Login")
        self.setGeometry(300, 200, 1000, 600)
        self.setStyleSheet("""
            QWidget {
                font-family: 'Segoe UI', Arial, sans-serif;
            }
        """)
        
        # Create main layout
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Left panel (Welcome/Info)
        left_panel = self.create_left_panel()
        main_layout.addWidget(left_panel, 1)  # 1 part
        
        # Right panel (Login form)
        right_panel = self.create_right_panel()
        main_layout.addWidget(right_panel, 1)  # 1 part
        
    def create_left_panel(self):
        """Create the left welcome panel"""
        panel = QWidget()
        panel.setObjectName("leftPanel")
        panel.setStyleSheet("""
            QWidget#leftPanel {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #1a2980, stop:1 #26d0ce);
            }
        """)
        
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(40, 40, 40, 40)
        
        # School logo/emblem
        emblem = QLabel("🇵🇰")
        emblem.setFont(QFont("Arial", 72))
        emblem.setAlignment(Qt.AlignCenter)
        emblem.setStyleSheet("margin-bottom: 20px;")
        
        # School name
        school_name = QLabel("EduTrack")
        school_name.setFont(QFont("Arial", 24, QFont.Bold))
        school_name.setStyleSheet("color: white; margin-bottom: 10px;")
        school_name.setAlignment(Qt.AlignCenter)
        
        # Motto
        motto = QLabel("Excellence in Education")
        motto.setFont(QFont("Arial", 12))
        motto.setStyleSheet("color: rgba(255, 255, 255, 0.8); margin-bottom: 30px;")
        motto.setAlignment(Qt.AlignCenter)
        
        # Features list
        features_frame = QFrame()
        features_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(255, 255, 255, 0.1);
                border-radius: 10px;
                padding: 20px;
            }
        """)
        
        features_layout = QVBoxLayout(features_frame)
        
        features = [
            " Student Management System",
            " Teacher & Staff Management",
            " Attendance Tracking",
            " Grade & Exam Management",
            " Fee Collection System",
            " Report Generation",
            " Library Management",
            " Parent Portal Access"
        ]
        
        for feature in features:
            label = QLabel(feature)
            label.setFont(QFont("Arial", 11))
            label.setStyleSheet("color: white; padding: 5px;")
            features_layout.addWidget(label)
        
        # Version info
        version = QLabel("Version 1.0")
        version.setFont(QFont("Arial", 9))
        version.setStyleSheet("color: rgba(255, 255, 255, 0.6); margin-top: 20px;")
        version.setAlignment(Qt.AlignCenter)
        
        # Add widgets to layout
        layout.addStretch(1)
        layout.addWidget(emblem)
        layout.addWidget(school_name)
        layout.addWidget(motto)
        layout.addWidget(features_frame)
        layout.addWidget(version)
        layout.addStretch(1)
        
        return panel
        
    def create_right_panel(self):
        """Create the right login panel"""
        panel = QWidget()
        panel.setStyleSheet("background-color: white;")
        
        layout = QVBoxLayout(panel)
        layout.setContentsMargins(60, 40, 60, 40)
        
        # Title
        title = QLabel("Login to System")
        title.setFont(QFont("Arial", 28, QFont.Bold))
        title.setStyleSheet("color: #2c3e50; margin-bottom: 10px;")
        title.setAlignment(Qt.AlignCenter)
        
        subtitle = QLabel("Enter your credentials to access the system")
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setStyleSheet("color: #7f8c8d; margin-bottom: 40px;")
        subtitle.setAlignment(Qt.AlignCenter)
        
        # Login form container
        form_container = QFrame()
        form_container.setFrameShape(QFrame.NoFrame)
        
        form_layout = QVBoxLayout(form_container)
        form_layout.setSpacing(20)
        
        # Username field
        username_label = QLabel("Username")
        username_label.setFont(QFont("Arial", 11, QFont.Bold))
        username_label.setStyleSheet("color: #2c3e50;")
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        self.username_input.setMinimumHeight(45)
        self.username_input.setStyleSheet("""
            QLineEdit {
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 14px;
                background-color: #f8f9fa;
            }
            QLineEdit:focus {
                border-color: #3498db;
                background-color: white;
            }
        """)
        
        # Password field
        password_label = QLabel("Password")
        password_label.setFont(QFont("Arial", 11, QFont.Bold))
        password_label.setStyleSheet("color: #2c3e50;")
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(45)
        self.password_input.setStyleSheet("""
            QLineEdit {
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 14px;
                background-color: #f8f9fa;
            }
            QLineEdit:focus {
                border-color: #3498db;
                background-color: white;
            }
        """)
        
        # Show password checkbox
        self.show_password = QCheckBox("Show Password")
        self.show_password.setStyleSheet("color: #7f8c8d;")
        self.show_password.toggled.connect(self.toggle_password_visibility)
        
        # User type (for demo purposes)
        user_type_label = QLabel("Login As")
        user_type_label.setFont(QFont("Arial", 11, QFont.Bold))
        user_type_label.setStyleSheet("color: #2c3e50;")
        
        self.user_type_combo = QComboBox()
        self.user_type_combo.addItems(["Administrator", "Teacher", "Accountant", "Principal"])
        self.user_type_combo.setMinimumHeight(45)
        self.user_type_combo.setStyleSheet("""
            QComboBox {
                padding: 12px;
                border: 2px solid #ddd;
                border-radius: 8px;
                font-size: 14px;
                background-color: #f8f9fa;
            }
            QComboBox:focus {
                border-color: #3498db;
            }
            QComboBox::drop-down {
                border: none;
            }
        """)
        
        # Login button
        self.login_button = QPushButton("Login")
        self.login_button.setMinimumHeight(50)
        self.login_button.setStyleSheet("""
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
                padding: 12px;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #1c6ea4;
            }
            QPushButton:disabled {
                background-color: #bdc3c7;
            }
        """)
        self.login_button.clicked.connect(self.authenticate)
        
        # Forgot password link
        forgot_password = QLabel('<a href="#" style="color: #3498db; text-decoration: none;">Forgot Password?</a>')
        forgot_password.setFont(QFont("Arial", 10))
        forgot_password.setAlignment(Qt.AlignCenter)
        forgot_password.linkActivated.connect(self.show_forgot_password)
        
        # Demo credentials
        demo_label = QLabel("")
        demo_label.setFont(QFont("Arial", 10))
        demo_label.setStyleSheet("color: #7f8c8d; margin-top: 20px;")
        demo_label.setAlignment(Qt.AlignCenter)
        
        demo_creds = QLabel("")
        demo_creds.setFont(QFont("Arial", 9))
        demo_creds.setStyleSheet("color: #95a5a6; background-color: #f8f9fa; padding: 10px; border-radius: 5px;")
        demo_creds.setAlignment(Qt.AlignCenter)
        demo_creds.setWordWrap(True)
        
        # Add widgets to form layout
        form_layout.addWidget(username_label)
        form_layout.addWidget(self.username_input)
        form_layout.addWidget(password_label)
        form_layout.addWidget(self.password_input)
        form_layout.addWidget(self.show_password)
        form_layout.addWidget(user_type_label)
        form_layout.addWidget(self.user_type_combo)
        form_layout.addWidget(self.login_button)
        form_layout.addWidget(forgot_password)
        
        # Add widgets to main layout
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(form_container)
        layout.addWidget(demo_label)
        layout.addWidget(demo_creds)
        layout.addStretch()
        
        # Set Enter key to trigger login
        self.password_input.returnPressed.connect(self.authenticate)
        
        # Focus on username field
        self.username_input.setFocus()
        
        return panel
        
    def toggle_password_visibility(self, checked):
        """Toggle password visibility"""
        if checked:
            self.password_input.setEchoMode(QLineEdit.Normal)
        else:
            self.password_input.setEchoMode(QLineEdit.Password)
            
    def show_forgot_password(self):
        """Show forgot password dialog"""
        QMessageBox.information(self, "Forgot Password", 
            "Please contact system administrator at:\n"
            "📧 admin@school.edu.pk\n"
            "📞 +92-51-1234567")
            
    def authenticate(self):
        """Authenticate user credentials"""
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()
        
        # Validate inputs
        if not username or not password:
            self.shake_window()
            QMessageBox.warning(self, "Login Failed", 
                "Please enter both username and password!")
            return
            
        # Check if max attempts reached
        self.attempts += 1
        remaining = self.max_attempts - self.attempts
        
        if self.attempts > self.max_attempts:
            QMessageBox.critical(self, "Access Denied",
                "Maximum login attempts reached!\n"
                "Please contact administrator.")
            self.login_button.setEnabled(False)
            QTimer.singleShot(30000, lambda: self.login_button.setEnabled(True))
            return
            
        # Show processing state
        original_text = self.login_button.text()
        self.login_button.setText("Authenticating...")
        self.login_button.setEnabled(False)
        
        # Authenticate with database
        user_info = self.db_handler.authenticate_user(username, password)
        
        if user_info:
            # Successful login
            self.login_button.setText("Login Successful!")
            self.login_button.setStyleSheet("""
                QPushButton {
                    background-color: #27ae60;
                    color: white;
                    border: none;
                    border-radius: 8px;
                    font-size: 16px;
                    font-weight: bold;
                    padding: 12px;
                }
            """)
            
            QTimer.singleShot(500, lambda: self.login_successful.emit(user_info))
            
        else:
            # Failed login
            self.login_button.setText(original_text)
            self.login_button.setEnabled(True)
            
            if remaining > 0:
                self.shake_window()
                QMessageBox.warning(self, "Login Failed",
                    f"Invalid username or password!\n"
                    f"Remaining attempts: {remaining}")
            else:
                QMessageBox.critical(self, "Access Denied",
                    "Maximum login attempts reached!")
                self.login_button.setEnabled(False)
                QTimer.singleShot(30000, lambda: self.login_button.setEnabled(True))
                
    def shake_window(self):
        """Create shake animation for invalid login"""
        animation = QPropertyAnimation(self, b"pos")
        animation.setDuration(200)
        animation.setLoopCount(2)
        animation.setEasingCurve(QEasingCurve.InOutQuad)
        
        start_pos = self.pos()
        animation.setKeyValueAt(0, start_pos)
        animation.setKeyValueAt(0.2, start_pos + QPoint(10, 0))
        animation.setKeyValueAt(0.4, start_pos + QPoint(-10, 0))
        animation.setKeyValueAt(0.6, start_pos + QPoint(10, 0))
        animation.setKeyValueAt(0.8, start_pos + QPoint(-10, 0))
        animation.setKeyValueAt(1, start_pos)
        
        animation.start()
        
    def keyPressEvent(self, event):
        """Handle key press events"""
        if event.key() == Qt.Key_Escape:
            reply = QMessageBox.question(self, "Exit", 
                "Are you sure you want to exit?", 
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply == QMessageBox.Yes:
                self.close()
        super().keyPressEvent(event)

if __name__ == "__main__":
    """Test the login window"""
    import sys
    from PyQt5.QtWidgets import QApplication
    from database_handler_transaction import DatabaseHandler
    
    app = QApplication(sys.argv)
    
    db = DatabaseHandler()
    if not db.connect():
        print("Failed to connect to database")
        sys.exit(1)
        
    window = LoginWindow(db)
    window.show()
    
    sys.exit(app.exec_())