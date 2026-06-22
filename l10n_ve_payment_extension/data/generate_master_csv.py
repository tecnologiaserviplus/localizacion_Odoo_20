import csv

csv_file = r"C:\xampp\htdocs\Odoo_19\custom_addons\l10n_ve_payment_extension\data\decreto_1818.csv"

# Columns: concepto,codigo,tipo_persona,residente,base_imponible,porcentaje,aplica_sustraendo,usa_tarifa_2
data = [
    # HONORARIOS PROFESIONALES
    ["Honorarios Profesionales (PNR)", "002", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Honorarios Profesionales (PNNR)", "003", "natural", "False", 90.0, 34.0, 0.0, "False"],
    ["Honorarios Profesionales (PJD)", "004", "juridica", "True", 100.0, 5.0, 0.0, "False"],
    ["Honorarios Profesionales (PJND)", "005", "juridica", "False", 90.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # HONORARIOS PROF. EN HIPODROMOS
    ["Honorarios Prof. en Hipódromos (PNR)", "010", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Honorarios Prof. en Hipódromos (PNNR)", "011", "natural", "False", 90.0, 34.0, "False", "False"],
    
    # HONORARIOS PROF. EN CENTROS DE SALUD
    ["Honorarios Prof. en Centros de Salud (PNR)", "012", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Honorarios Prof. en Centros de Salud (PNNR)", "013", "natural", "False", 90.0, 34.0, "False", "False"],
    
    # COMISIONES ENAJENACION INMUEBLES
    ["Comisiones Enajenación Inmuebles (PNR)", "014", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Comisiones Enajenación Inmuebles (PNNR)", "015", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Comisiones Enajenación Inmuebles (PJD)", "016", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Comisiones Enajenación Inmuebles (PJND)", "017", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # COMISIONES MERCANTILES Y OTRAS
    ["Comisiones Mercantiles y Otras (PNR)", "018", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Comisiones Mercantiles y Otras (PNNR)", "019", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Comisiones Mercantiles y Otras (PJD)", "020", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Comisiones Mercantiles y Otras (PJND)", "021", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # INTERESES ART. 27 # 2
    ["Intereses Art 27 LISLR (PNNR)", "022", "natural", "False", 95.0, 34.0, "False", "False"],
    ["Intereses Art 27 LISLR (PJND)", "023", "juridica", "False", 95.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # INTERESES ART. 52 PARAGRAFO 2
    ["Intereses Art 52 LISLR (PJND)", "024", "juridica", "False", 100.0, 4.95, "False", "False"],
    
    # INTERESES
    ["Intereses (PNR)", "025", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Intereses (PNNR)", "026", "natural", "False", 95.0, 34.0, "False", "False"],
    ["Intereses (PJD)", "027", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Intereses (PJND)", "028", "juridica", "False", 95.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # AGENCIAS DE NOTICIAS INTERNACIONALES
    ["Agencias de Noticias Internacionales (PJND)", "029", "juridica", "False", 15.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # FLETES Y GTOS DE TRANSP. INTERNAC.
    ["Fletes y Gastos Transp. Internacional (PJND)", "031", "juridica", "False", 5.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # FLETES EN EL PAIS A EMP. INTERNAC.
    ["Fletes Nacionales a Emp. Internacionales (PJND)", "031", "juridica", "False", 10.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # EXHIBICION DE PELICULAS
    ["Exhibición de Películas (PNNR)", "032", "natural", "False", 25.0, 34.0, "False", "False"],
    ["Exhibición de Películas (PJND)", "033", "juridica", "False", 25.0, 0.0, "False", "True"], # TARIFA 2
    
    # REGALIAS
    ["Regalías (PNNR)", "034", "natural", "False", 90.0, 34.0, "False", "False"],
    ["Regalías (PJND)", "035", "juridica", "False", 90.0, 0.0, "False", "True"], # TARIFA 2
    
    # ASISTENCIA TECNICA
    ["Asistencia Técnica (PNNR)", "036", "natural", "False", 30.0, 34.0, "False", "False"],
    ["Asistencia Técnica (PJND)", "037", "juridica", "False", 30.0, 0.0, "False", "True"], # TARIFA 2
    
    # SERVICIOS TECNOLOGICOS
    ["Servicios Tecnológicos (PNNR)", "038", "natural", "False", 50.0, 34.0, "False", "False"],
    ["Servicios Tecnológicos (PJND)", "039", "juridica", "False", 50.0, 0.0, "False", "True"], # TARIFA 2
    
    # PRIMAS DE SEGURO Y REASEG.
    ["Primas de Seguro y Reaseguros (PJND)", "040", "juridica", "False", 30.0, 10.0, "False", "False"],
    
    # GANANCIAS EN JUEGOS Y APUESTAS
    ["Ganancias en Juegos y Apuestas (PNR)", "041", "natural", "True", 100.0, 34.0, "False", "False"],
    ["Ganancias en Juegos y Apuestas (PNNR)", "042", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Ganancias en Juegos y Apuestas (PJD)", "043", "juridica", "True", 100.0, 34.0, "False", "False"],
    ["Ganancias en Juegos y Apuestas (PJND)", "044", "juridica", "False", 100.0, 34.0, "False", "False"],
    
    # PREMIOS LOTERIA E HIPODROMOS
    ["Premios Lotería e Hipódromos (PNR)", "045", "natural", "True", 100.0, 16.0, "False", "False"],
    ["Premios Lotería e Hipódromos (PNNR)", "046", "natural", "False", 100.0, 16.0, "False", "False"],
    ["Premios Lotería e Hipódromos (PJD)", "047", "juridica", "True", 100.0, 16.0, "False", "False"],
    ["Premios Lotería e Hipódromos (PJND)", "048", "juridica", "False", 100.0, 16.0, "False", "False"],
    
    # PROPIETARIOS DE ANIMALES DE CARRERAS
    ["Propietarios de Animales de Carreras (PNR)", "049", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Propietarios de Animales de Carreras (PNNR)", "050", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Propietarios de Animales de Carreras (PJD)", "051", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Propietarios de Animales de Carreras (PJND)", "052", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # SERVICIOS
    ["Servicios (PNR)", "053", "natural", "True", 100.0, 1.0, "True", "False"],
    ["Servicios (PNNR)", "054", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Servicios (PJD)", "055", "juridica", "True", 100.0, 2.0, "False", "False"],
    ["Servicios (PJND)", "056", "juridica", "False", 100.0, 0.0, 0.0, "True"], # TARIFA 2
    
    # ARRENDAMIENTO BIENES INMUEBLES
    ["Arrendamiento Bienes Inmuebles (PNR)", "057", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Arrendamiento Bienes Inmuebles (PNNR)", "058", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Arrendamiento Bienes Inmuebles (PJD)", "059", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Arrendamiento Bienes Inmuebles (PJND)", "060", "juridica", "False", 100.0, 0.0, "False", "True"], # TARIFA 2
    
    # ARRENDAMIENTO BIENES MUEBLES
    ["Arrendamiento Bienes Muebles (PNR)", "061", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Arrendamiento Bienes Muebles (PNNR)", "062", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Arrendamiento Bienes Muebles (PJD)", "063", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Arrendamiento Bienes Muebles (PJND)", "064", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # PAGOS DE TARJETAS DE CREDITO O CONSUMO
    ["Pagos Tarjetas de Crédito o Consumo (PNR)", "065", "natural", "True", 100.0, 3.0, "False", "False"],
    ["Pagos Tarjetas de Crédito o Consumo (PNNR)", "066", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Pagos Tarjetas de Crédito o Consumo (PJD)", "067", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Pagos Tarjetas de Crédito o Consumo (PJND)", "068", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # PAGO DE GASOLINA
    ["Pago Gasolina con Tarjeta de Crédito (PNR)", "069", "natural", "True", 100.0, 1.0, "False", "False"],
    ["Pago Gasolina con Tarjeta de Crédito (PJD)", "070", "juridica", "True", 100.0, 1.0, "False", "False"],
    
    # FLETES Y GASTOS TRANSPORTE NACIONAL
    ["Fletes y Gastos de Transporte Nacional (PNR)", "071", "natural", "True", 100.0, 1.0, "True", "False"],
    ["Fletes y Gastos de Transporte Nacional (PJD)", "072", "juridica", "True", 100.0, 3.0, "False", "False"],
    
    # PAGO EMP DE SEGURO A CORREDORES
    ["Pago de Emp de Seguro a Corredores (PNR)", "073", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Pago de Emp de Seguro a Corredores (PJD)", "074", "juridica", "True", 100.0, 5.0, "False", "False"],
    
    # PAGO DE EMPRESAS DE SEGURO POR REPARACION
    ["Pago Emp de Seguros por Reparación (PNR)", "075", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Pago Emp de Seguros por Reparación (PJD)", "076", "juridica", "True", 100.0, 5.0, "False", "False"],
    
    # PAGO DE EMPRESAS DE SEGURO A CENTROS DE SALUD
    ["Pago Emp de Seguros a Centros Salud (PNR)", "077", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Pago Emp de Seguros a Centros Salud (PJD)", "078", "juridica", "True", 100.0, 5.0, "False", "False"],
    
    # PAGOS POR ADQUISICION DE FONDOS DE COMERCIO
    ["Pagos por Adquisición de Fondos Comercio (PNR)", "079", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Pagos por Adquisición de Fondos Comercio (PNNR)", "080", "natural", "False", 100.0, 34.0, "False", "False"],
    ["Pagos por Adquisición de Fondos Comercio (PJD)", "081", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Pagos por Adquisición de Fondos Comercio (PJND)", "082", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # PUBLICIDAD Y PROPAGANDA
    ["Publicidad y Propaganda (PNR)", "083", "natural", "True", 100.0, 3.0, "True", "False"],
    ["Publicidad y Propaganda (PJD)", "084", "juridica", "True", 100.0, 5.0, "False", "False"],
    ["Publicidad y Propaganda (PJND)", "085", "juridica", "False", 100.0, 5.0, "False", "False"],
    
    # PUBLICIDAD Y PROPAGANDA EMISORAS DE RADIO
    ["Publicidad y Propaganda Emisoras de Radio (PJD)", "086", "juridica", "True", 100.0, 3.0, 0.0, "False"],
]

with open(csv_file, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(["concepto", "codigo", "tipo_persona", "residente", "base_imponible", "porcentaje", "aplica_sustraendo", "usa_tarifa_2"])
    for row in data:
        writer.writerow(row)

print("CSV Master created.")
