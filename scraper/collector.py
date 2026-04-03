import requests
import pandas as pd
import json
import time
import random
from datetime import datetime


# ============================================
# CONFIGURACIÓN - Zonas de CDMX representativas
# ============================================

DIRECCIONES = [
    {"id": 1, "nombre": "Polanco (Premium)", "lat": 19.4319, "lng": -99.1927},
    {"id": 2, "nombre": "Roma Norte (Media-Alta)", "lat": 19.4180, "lng": -99.1624},
    {"id": 3, "nombre": "Condesa (Media-Alta)", "lat": 19.4116, "lng": -99.1751},
    {"id": 4, "nombre": "Centro Histórico (Media)", "lat": 19.4326, "lng": -99.1332},
    {"id": 5, "nombre": "Coyoacán (Media)", "lat": 19.3467, "lng": -99.1617},
    {"id": 6, "nombre": "Iztapalapa (Periférica)", "lat": 19.3557, "lng": -99.0591},
    {"id": 7, "nombre": "Ecatepec (Periférica)", "lat": 19.6013, "lng": -99.0600},
    {"id": 8, "nombre": "Tlalpan (Sur)", "lat": 19.2974, "lng": -99.1614},
    {"id": 9, "nombre": "Azcapotzalco (Norte)", "lat": 19.4876, "lng": -99.1855},
    {"id": 10, "nombre": "Xochimilco (Periférica Sur)", "lat": 19.2571, "lng": -99.1041},
]

PRODUCTOS = [
    "Big Mac",
    "Coca-Cola 500ml",
    "Agua 1L"
]

# ============================================
# RECOLECCIÓN - Rappi (API no oficial)
# ============================================
def get_rappi_data(lat, lng, zona_nombre):
    """Recolecta datos de Rappi para una coordenada dada"""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    
    url = f"https://services.rappi.com.mx/api/ms/web-gateway/dynamic-home/content/city?lat={lat}&lng={lng}"
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return {
                "plataforma": "Rappi",
                "zona": zona_nombre,
                "lat": lat,
                "lng": lng,
                "restaurantes_disponibles": len(data) if isinstance(data, list) else 1,
                "status": "OK"
            }
    except Exception as e:
        print(f"  ⚠ Rappi bloqueó {zona_nombre}: {e}")
    
    return {
        "plataforma": "Rappi",
        "zona": zona_nombre,
        "lat": lat,
        "lng": lng,
        "restaurantes_disponibles": None,
        "status": "BLOCKED"
    }
# ============================================
# RECOLECCIÓN - Uber Eats (API no oficial)
# ============================================
def get_ubereats_data(lat, lng, zona_nombre):
    """Recolecta datos de Uber Eats para una coordenada dada"""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "application/json",
        "x-csrf-token": "x",
    }
    
    url = f"https://www.ubereats.com/api/getFeedV1?localeCode=mx"
    
    payload = {
        "cacheKey": f"{lat},{lng}",
        "feedSessionId": "test",
        "userQuery": "",
        "latitude": lat,
        "longitude": lng,
        "pageInfo": {"offset": 0, "pageSize": 5}
    }
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            restaurants = data.get("data", {}).get("feedItems", [])
            return {
                "plataforma": "Uber Eats",
                "zona": zona_nombre,
                "lat": lat,
                "lng": lng,
                "restaurantes_disponibles": len(restaurants),
                "status": "OK"
            }
    except Exception as e:
        print(f"  ⚠ Uber Eats bloqueó {zona_nombre}: {e}")
    
    return {
        "plataforma": "Uber Eats",
        "zona": zona_nombre,
        "lat": lat,
        "lng": lng,
        "restaurantes_disponibles": None,
        "status": "BLOCKED"
    }
# ============================================
# RECOLECCIÓN - Didi (API no oficial)
# ============================================
def get_didi_data(lat, lng, zona_nombre):

    """Recolecta datos de DiDi Food para una coordenada dada"""

    headers = {

        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Accept-Language": "es-MX,es;q=0.9",
    }

    url = f"https://api.didiglobal.com/demand/api/v1/mx/food/homepage?lat={lat}&lng={lng}&city_id=1"  
    try:
        response = requests.get(url, headers=headers, timeout=10)
        if response.status_code == 200:
            data = response.json()
            return {
                "plataforma": "DiDi Food",
                "zona": zona_nombre,
                "lat": lat,
                "lng": lng,
                "restaurantes_disponibles": len(data) if isinstance(data, list) else 1,
                "status": "OK"
            }
    except Exception as e:
        print(f"  ⚠ DiDi Food bloqueó {zona_nombre}: {e}")
    return {
        "plataforma": "DiDi Food",
        "zona": zona_nombre,
        "lat": lat,
        "lng": lng,
        "restaurantes_disponibles": None,
        "status": "BLOCKED"
    }
# ============================================
# RECOLECCIÓN - Rappi (API no oficial)
# ============================================
def get_manual_data():
    """
    Datos recolectados manualmente.
    Fuente: observación directa en apps (CDMX, 01 Abril 2026)
    Zonas: Polanco, Roma Norte, Iztapalapa
    Productos: Big Mac, Coca-Cola 500ml, Papas fritas
    """
    print("\n📋 Cargando datos reales recolectados manualmente...")
    
    datos = [
        # POLANCO - Big Mac
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Rappi", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 32, "service_fee": 5, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Uber Eats", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 29, "service_fee": 8.75, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "DiDi Food", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 13, "service_fee": 8.75, "tiempo_entrega_min": 30, "descuento_activo": False},
        # POLANCO - Coca-Cola
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Rappi", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 20, "service_fee": 3.9, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Uber Eats", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 29, "service_fee": 6.85, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "DiDi Food", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 13, "service_fee": 6, "tiempo_entrega_min": 30, "descuento_activo": False},
        # POLANCO - Papas
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Rappi", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 32, "service_fee": 3.9, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Uber Eats", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 29, "service_fee": 6.57, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "DiDi Food", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 13, "service_fee": 6, "tiempo_entrega_min": 30, "descuento_activo": False},
        # ROMA NORTE - Big Mac
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Rappi", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 9, "service_fee": 5, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Uber Eats", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 34, "service_fee": 11.25, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "DiDi Food", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 13, "service_fee": 12.5, "tiempo_entrega_min": 30, "descuento_activo": False},
        # ROMA NORTE - Coca-Cola
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Rappi", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 9.9, "service_fee": 3.9, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Uber Eats", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 34, "service_fee": 7.95, "tiempo_entrega_min": 22, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "DiDi Food", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 13, "service_fee": 6.9, "tiempo_entrega_min": 30, "descuento_activo": False},
        # ROMA NORTE - Papas
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Rappi", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 9.9, "service_fee": 3.9, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Uber Eats", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 29, "service_fee": 6.57, "tiempo_entrega_min": 25, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "DiDi Food", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 13, "service_fee": 6.9, "tiempo_entrega_min": 41, "descuento_activo": False},
        # IZTAPALAPA - Big Mac
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Rappi", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 9.9, "service_fee": 5, "tiempo_entrega_min": 49, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Uber Eats", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 32, "service_fee": 8.75, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "DiDi Food", "producto": "Big Mac", "precio_producto": 125, "delivery_fee": 15, "service_fee": 8.75, "tiempo_entrega_min": 29, "descuento_activo": False},
        # IZTAPALAPA - Coca-Cola
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Rappi", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 9, "service_fee": 3.9, "tiempo_entrega_min": 49, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Uber Eats", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 32, "service_fee": 7.95, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "DiDi Food", "producto": "Coca-Cola 500ml", "precio_producto": 55, "delivery_fee": 15, "service_fee": 6, "tiempo_entrega_min": 29, "descuento_activo": False},
        # IZTAPALAPA - Papas
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Rappi", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 9, "service_fee": 3.9, "tiempo_entrega_min": 49, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Uber Eats", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 32, "service_fee": 7.95, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "DiDi Food", "producto": "Papas fritas", "precio_producto": 69, "delivery_fee": 15, "service_fee": 6, "tiempo_entrega_min": 29, "descuento_activo": False},
     # ORDEN GRANDE - Polanco (~1pm)
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Rappi", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 9.90, "service_fee": 20, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "Uber Eats", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 45, "service_fee": 25.69, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Polanco", "tipo_zona": "premium", "plataforma": "DiDi Food", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 13, "service_fee": 25.69, "tiempo_entrega_min": 30, "descuento_activo": False},
        # ORDEN GRANDE - Roma Norte (~1pm)
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Rappi", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 9.90, "service_fee": 20, "tiempo_entrega_min": 32, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "Uber Eats", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 33, "service_fee": 25.69, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Roma Norte", "tipo_zona": "media_alta", "plataforma": "DiDi Food", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 13, "service_fee": 25.69, "tiempo_entrega_min": 30, "descuento_activo": False},
        # ORDEN GRANDE - Iztapalapa (~1pm)
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Rappi", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 9.90, "service_fee": 20, "tiempo_entrega_min": 49, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "Uber Eats", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 32, "service_fee": 25.69, "tiempo_entrega_min": 27, "descuento_activo": False},
        {"zona": "Iztapalapa", "tipo_zona": "periferica", "plataforma": "DiDi Food", "producto": "Combo Grande (Nuggets+McFlurry+BigMac)", "precio_producto": 367, "delivery_fee": 15, "service_fee": 26.39, "tiempo_entrega_min": 29, "descuento_activo": False},   
      ]

    return pd.DataFrame(datos)

# ============================================
# EJECUCIÓN PRINCIPAL
# ============================================

if __name__ == "__main__":
    print("🚀 Iniciando recolección de datos competitivos...")
    print(f"📅 Fecha y hora: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print(f"📍 Zonas a cubrir: {len(DIRECCIONES)}")
    print("-" * 50)

    resultados_api = []

    for direccion in DIRECCIONES[:3]:  # Probamos con 3 primero
        print(f"\n📍 Procesando: {direccion['nombre']}")
        
        rappi = get_rappi_data(direccion["lat"], direccion["lng"], direccion["nombre"])
        resultados_api.append(rappi)
        time.sleep(random.uniform(1, 4))  # Rate limiting ético

        uber = get_ubereats_data(direccion["lat"], direccion["lng"], direccion["nombre"])
        resultados_api.append(uber)
        time.sleep(random.uniform(1, 4))
        
        didi = get_didi_data(direccion["lat"], direccion["lng"], direccion["nombre"])
        resultados_api.append(didi)
        time.sleep(random.uniform(1, 4))

    # Guardar resultados API
    df_api = pd.DataFrame(resultados_api)
    df_api.to_csv("data/raw/api_results.csv", index=False)
    print(f"\n✅ Resultados API guardados: {len(df_api)} registros")

    # Cargar datos manuales (Plan B robusto)
    df_manual = get_manual_data()
    df_manual["precio_final"] = df_manual["precio_producto"] + df_manual["delivery_fee"] + df_manual["service_fee"]
    df_manual["source"] = "manual"
    df_api["source"] = df_api["status"].apply(lambda x: "automated" if x == "OK" else "blocked")
    df_manual["fecha_recoleccion"] = datetime.now().strftime('%Y-%m-%d %H:%M')
    df_manual.to_csv("data/raw/manual_data.csv", index=False)
    print(f"✅ Datos manuales guardados: {len(df_manual)} registros")

    print("\n🎯 Recolección completada.")
    print("📂 Archivos generados en data/raw/")