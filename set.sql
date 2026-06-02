CREATE DATABASE encurtador;
CREATE USER 'app_user'@'localhost' IDENTIFIED BY 'SUA_SENHA_AQUI';
GRANT ALL PRIVILEGES ON encurtador.* TO 'app_user'@'localhost';
FLUSH PRIVILEGES;