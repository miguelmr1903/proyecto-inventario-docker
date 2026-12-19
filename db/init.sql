CREATE TABLE IF NOT EXISTS productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(120) NOT NULL,
    categoria VARCHAR(80) NOT NULL,
    cantidad INT NOT NULL DEFAULT 0,
    precio DECIMAL(10, 2) NOT NULL DEFAULT 0.00,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO productos (nombre, categoria, cantidad, precio) VALUES
    ('Teclado Mecánico', 'Periféricos', 15, 180000.00),
    ('Mouse Inalámbrico', 'Periféricos', 25, 65000.00),
    ('Monitor 24 pulgadas', 'Pantallas', 8, 520000.00);