# config.py
"""
Configuration file for Pakistani Academic Management System
Database connection settings and system configuration
"""

import pyodbc
import sys
from typing import Optional

class Config:
    """System configuration class"""
    
    # Application settings
    APP_NAME = "Pakistani Academic Management System"
    APP_VERSION = "2.0"
    APP_AUTHOR = "Pakistani Education Board"
    
    # Database settings
    @staticmethod
    def get_connection_strings():
        """Return list of possible connection strings to try"""
        return [
            # SQL Server Express with Windows Authentication
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=localhost\\SQLEXPRESS;'
            'DATABASE=PakistaniAcademicManagement;'
            'Trusted_Connection=yes;'
            'Connection Timeout=30;',
            
            # Default SQL Server instance
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=localhost;'
            'DATABASE=PakistaniAcademicManagement;'
            'Trusted_Connection=yes;'
            'Connection Timeout=30;',
            
            # For older ODBC driver
            'DRIVER={SQL Server};'
            'SERVER=localhost;'
            'DATABASE=PakistaniAcademicManagement;'
            'Trusted_Connection=yes;'
            'Connection Timeout=30;',
        ]
    
    @staticmethod
    def test_connections() -> Optional[str]:
        """Test all connection strings and return working one"""
        print("🔍 Testing database connections...")
        
        for conn_str in Config.get_connection_strings():
            try:
                # Extract server name for display
                server = conn_str.split('SERVER=')[1].split(';')[0]
                print(f"  Testing connection to: {server}")
                
                conn = pyodbc.connect(conn_str)
                cursor = conn.cursor()
                
                # Test with a simple query
                cursor.execute("SELECT @@VERSION")
                version = cursor.fetchone()[0]
                
                cursor.execute("SELECT DB_NAME()")
                db_name = cursor.fetchone()[0]
                
                conn.close()
                
                print(f"  ✅ Connected to: {server} | Database: {db_name}")
                print(f"  SQL Server Version: {version[:50]}...")
                
                return conn_str
                
            except Exception as e:
                print(f"  ❌ Failed: {str(e)[:60]}...")
                continue
        
        return None
    
    @staticmethod
    def get_default_user_credentials():
        """Return default login credentials"""
        return {
            'admin': {
                'username': 'admin',
                'password': 'admin123',
                'type': 'Admin'
            },
            'teacher': {
                'username': 'teacher',
                'password': 'teacher123',
                'type': 'Teacher'
            }
        }
    
    @staticmethod
    def get_school_info():
        """Return default school information"""
        return {
            'name': 'Pakistani International School',
            'address': 'Islamabad, Pakistan',
            'phone': '+92-51-1234567',
            'email': 'info@school.edu.pk',
            'motto': 'Excellence in Education with Pakistani Values'
        }

if __name__ == "__main__":
    """Test configuration when run directly"""
    print(f"\n{'='*60}")
    print(f"{Config.APP_NAME} - Configuration Test")
    print(f"{'='*60}")
    
    # Test database connections
    working_conn = Config.test_connections()
    
    if working_conn:
        print(f"\n✅ Configuration test PASSED!")
        print(f"Working connection string: {working_conn[:80]}...")
    else:
        print(f"\n❌ Configuration test FAILED!")
        print("Please check:")
        print("1. SQL Server is running")
        print("2. Database 'PakistaniAcademicManagement' exists")
        print("3. ODBC Driver 17 is installed")
        
    print(f"\nDefault users:")
    for user, creds in Config.get_default_user_credentials().items():
        print(f"  {user}: {creds['username']} / {creds['password']}")
    
    print(f"\n{'='*60}")