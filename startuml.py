@startuml
left to right direction

actor "Пользователь" as User
actor "Администратор" as Admin

rectangle "Облачное хранилище кода" {
    usecase "Войти в систему" as UC1
    usecase "Загрузить проект" as UC2
    usecase "Просмотреть проекты" as UC3
    usecase "Найти проект" as UC4
    usecase "Скачать файл" as UC5
    usecase "Удалить проект" as UC6
    usecase "Управлять пользователями" as UC7
}

User --> UC1
User --> UC2
User --> UC3
User --> UC4
User --> UC5
User --> UC6

Admin --> UC1
Admin --> UC3
Admin --> UC7

@enduml