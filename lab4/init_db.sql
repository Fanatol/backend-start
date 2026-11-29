-- проверка внешних ключей
PRAGMA foreign_keys = ON;

-- удаление старых таблиц
DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS companies;

-- создание таблицы компаний
CREATE TABLE companies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

-- создание таблицы пользователей
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    age INTEGER NOT NULL,
    city TEXT NOT NULL,
    company_id INTEGER REFERENCES companies(id) ON DELETE SET NULL
);

-- 3 компании
INSERT INTO companies (name, city) VALUES
    ('ТехноСофт', 'Москва'),
    ('ВебСтудия', 'Казань'),
    ('ДатаЛаб', 'Владимир');

-- 8 пользователей
INSERT INTO users (name, email, age, city, company_id) VALUES
    ('Андрей',  'andrey@mail.ru',  42, 'Москва',   1),
    ('Мария',   'maria@mail.ru',   34, 'Москва',   1),
    ('Николай', 'nikolay@mail.ru', 25, 'Казань',   2),
    ('Степан',  'stepan@mail.ru',  67, 'Казань',   2),
    ('Алиса',   'alisa@mail.ru',   52, 'Владимир', 3),
    ('Ольга',   'olga@mail.ru',    28, 'Владимир', NULL),
    ('Пётр',    'petr@mail.ru',    45, 'Москва',   1),
    ('Елена',   'elena@mail.ru',   31, 'Казань',   NULL);