-- Base de datos de la floristería "La alegría de la huerta"
CREATE DATABASE IF NOT EXISTS `floristeria` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE `floristeria`;

CREATE TABLE IF NOT EXISTS `producto` (
  `id_producto` int(11) NOT NULL AUTO_INCREMENT,
  `titulo` varchar(150) NOT NULL,
  `categoria` varchar(50) NOT NULL,
  `precio` decimal(8,2) NOT NULL,
  `contenido` text NOT NULL,
  `imagen` varchar(100) NOT NULL,
  PRIMARY KEY (`id_producto`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

INSERT INTO `producto` (`titulo`, `categoria`, `precio`, `contenido`, `imagen`) VALUES
('Ramo de margaritas', 'Ramo', 23.00, 'Docena de margaritas violeta', 'margaritas.png');
