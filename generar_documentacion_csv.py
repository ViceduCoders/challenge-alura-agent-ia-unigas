import os
import pandas as pd

# Crear directorio data si no existe
os.makedirs("data", exist_ok=True)

# Datos de Unigas
data = {
    "categoria": [
        "General", "Filosofia", "Filosofia", "Servicios", "Servicios", "Servicios",
        "Ubicacion", "Ubicacion", "Repuestos", "Repuestos", "Repuestos", "Repuestos",
        "Encendido", "Marcas", "Servicio"
    ],
    "subcategoria": [
        "Empresa", "Mision", "Vision", "Servicio GLP", "Servicio GNV", "Servicio Gasolina",
        "Sede SJL", "Sede El Agustino", "Diafragmas", "Sellos", "Mangueras", "Conexiones",
        "Bujias", "Sistemas", "Horarios"
    ],
    "detalles": [
        "Multiservicios automotriz especializado en venta de repuestos y accesorios para sistemas a gas GNV y GLP.",
        "Brindar soluciones integrales en mantenimiento, repuestos y servicio técnico automotriz para sistemas de gas (GLP/GNV) y gasolina, garantizando seguridad, eficiencia y confianza a nuestros clientes.",
        "Ser la empresa líder en el sector automotriz multimarca en Lima, reconocida por la excelencia en repuestos de gas y atención personalizada.",
        "Instalación, mantenimiento preventivo/correctivo, calibración y diagnóstico de sistemas de Gas Licuado de Petróleo (GLP).",
        "Instalación, mantenimiento, conversión, regulación y diagnóstico especializado en sistemas de Gas Natural Vehicular (GNV).",
        "Servicio de afinamiento electrónico, mantenimiento de sistema de inyección, diagnóstico y reparación de motores a gasolina.",
        "Av. Próceres de la Independencia N° 2401, San Juan de Lurigancho (S.J.L.).",
        "Av. Ferrocarril N° 1084, El Agustino.",
        "Kits de diafragmas y repuestos de mantenimiento para reductores y reguladores de gas.",
        "O'rings y sellos de alta resistencia para conexiones de gas vehicular.",
        "Mangueras especializadas para alta y baja presión en sistemas GNV y GLP.",
        "Cañerías, conectores y válvulas para instalación y mantenimiento.",
        "Bujías de encendido optimizadas para motores convertidos a GNV / GLP y gasolina.",
        "Marcas originales comercializadas: Tomasetto Achille, BRC, Lovato, A.E.B, Landi Renzo, Zavoli, Hyundai Mobis.",
        "Atención de Lunes a Sábado de 8:00 am a 6:00 pm."
    ],
    "marca_o_modelo": [
        "Unigas E.I.R.L.", "Unigas E.I.R.L.", "Unigas E.I.R.L.", "GLP", "GNV", "Gasolina",
        "San Juan de Lurigancho", "El Agustino", "Tomasetto Achille / BRC / Lovato", "Varias marcas",
        "Varias marcas", "Varias marcas", "NGK Spark Plugs / Bosch", "Multimarca", "Unigas E.I.R.L."
    ],
    "ubicacion_sede": ["S.J.L. / El Agustino"] * 15,
    "contacto": ["986997682 / 922289677"] * 15
}

df = pd.DataFrame(data)
csv_path = "data/documentacion_unigas.csv"
df.to_csv(csv_path, index=False)
print("Archivo CSV 'documentacion_unigas.csv' creado exitosamente en /data")