import pytest
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Настройка подключения 
DATABASE_URL = "postgresql://postgres:rfkby3011@localhost:5432/QA"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Описание модели 
class Student(Base):
    __tablename__ = "students"  # ИСПРАВЛЕНО: добавлено __
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)

# Создаем таблицы в базе данных перед выполнением тестов
Base.metadata.create_all(bind=engine)


# --- ФИКСУРЫ для обеспечения стабильности ---

@pytest.fixture(scope="function")
def db_session():
    """
    Создает сессию, оборачивает каждый тест в транзакцию 
    и делает rollback после завершения теста для полной изоляции.
    """
    connection = engine.connect()
    transaction = connection.begin()
    Session = sessionmaker(bind=connection)
    session = Session()

    yield session

    session.close()
    transaction.rollback()  # Все изменения удаляются автоматически после теста
    connection.close()


# --- ТЕСТЫ ---

def test_add_student(db_session):
    """Тест на добавление студента."""
    # Подготовка
    new_student = Student(name="Test Student")

    # Действие
    db_session.add(new_student)
    db_session.commit()
    db_session.refresh(new_student)

    # Проверка
    query_student = db_session.query(Student).filter(Student.name == "Test Student").first()
    assert query_student is not None
    assert query_student.name == "Test Student"


def test_update_student(db_session):
    """Тест на изменение данных студента."""
    # Подготовка
    student = Student(name="Old Name")
    db_session.add(student)
    db_session.commit()

    # Действие: меняем имя
    student.name = "New Name"
    db_session.commit()

    # Проверка
    updated_student = db_session.query(Student).filter(Student.name == "New Name").first()
    assert updated_student is not None
    assert updated_student.name == "New Name"


def test_delete_student(db_session):
    """Тест на удаление студента."""
    # Подготовка
    student = Student(name="To Be Deleted")
    db_session.add(student)
    db_session.commit()

    # Проверяем, что он существует
    assert db_session.query(Student).filter(Student.name == "To Be Deleted").first() is not None

    # Действие: удаление
    db_session.delete(student)
    db_session.commit()

    # Проверка: его больше нет в базе
    deleted_student = db_session.query(Student).filter(Student.name == "To Be Deleted").first()
    assert deleted_student is None
