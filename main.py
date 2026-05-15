# main.py (updated)
import sys
from PyQt5.QtWidgets import QApplication, QSplashScreen
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap, QFont
from database_handler_transaction import DatabaseHandler
from login_window import LoginWindow
from main_window import MainWindow

class AcademicManagementApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        
        # Set application-wide font
        font = QFont("Segoe UI", 10)
        self.app.setFont(font)
        
        self.app.setApplicationName("EduTrack")
        self.app.setApplicationVersion("Version 1.0")
        
        # Show splash screen
        self.show_splash_screen()
        
        # Initialize database
        self.db_handler = DatabaseHandler()
        
        if not self.db_handler.connect():
            print("Failed to connect to database. Exiting...")
            sys.exit(1)
        
        # Show login window
        self.login_window = LoginWindow(self.db_handler)
        self.login_window.login_successful.connect(self.show_main_window)
        
        # Close splash and show login
        QTimer.singleShot(2000, self.show_login)
    
    def show_splash_screen(self):
        """Show splash screen"""
        pixmap = QPixmap(600, 400)
        pixmap.fill(Qt.white)
        
        self.splash = QSplashScreen(pixmap)
        self.splash.show()
        
        # Splash message
        self.splash.showMessage(
            "EduTrack\n"
            "Version 1.0\n\n"
            "Initializing database connection...",
            Qt.AlignBottom | Qt.AlignCenter,
            Qt.black
        )
    
    def show_login(self):
        """Show login window"""
        self.splash.close()
        self.login_window.show()
    
    def show_main_window(self, user_info):
        """Show main window after successful login"""
        self.main_window = MainWindow(user_info, self.db_handler)
        self.main_window.show()
        self.login_window.close()
    
    def run(self):
        """Run the application"""
        sys.exit(self.app.exec_())

if __name__ == "__main__":
    # Set high DPI scaling
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)
    
    # Create and run application
    app = AcademicManagementApp()
    app.run()