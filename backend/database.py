from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# رابط قاعدة البيانات: سنستخدم SQLite لأنها لا تحتاج تثبيت سيرفر خارجي وتنشئ ملفاً محلياً
SQLALCHEMY_DATABASE_URL = "sqlite:///./linkup.db"

# إنشاء المحرك (Engine) المسؤول عن التواصل مع قاعدة البيانات
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# إنشاء الجلسة (Session) التي سنستخدمها لقراءة وكتابة البيانات
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# الكلاس الأساسي الذي سترث منه جميع الجداول (Models)
Base = declarative_base()

# دالة مساعدة تفتح اتصالاً بقاعدة البيانات لكل طلب ثم تغلقه تلقائياً بعد الانتهاء
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()