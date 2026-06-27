from django.shortcuts import render
import requests



# Vista para la página principal (index)
def inicio(request):
    return render(request, 'app/index.html')

# Vista para la página de demos/proyectos
def demo(request):
    return render(request, 'app/demo.html')




def mostrar_dashboard_ia(request):
    url_fastapi = "https://api-ia-bitcoin.onrender.com/prediccion/bitcoin"
    contexto = {}
    
    try:
        respuesta = requests.get(url_fastapi, timeout=10)
        respuesta.raise_for_status() 
        datos_ia = respuesta.json()
        
        if "error" in datos_ia:
            contexto["errorIA"] = datos_ia["error"]
        else:
            contexto["datosIA"] = datos_ia
            
    except Exception as e:
        print(f"Error conectando con FastAPI: {e}")
        contexto["errorIA"] = "El motor predictivo se encuentra temporalmente fuera de línea."

    contexto["labels"] = ["Epoch 1", "Epoch 2", "Epoch 3", "Epoch 4", "Epoch 5", "Epoch 6"]
    contexto["values"] = [0.95, 0.45, 0.20, 0.08, 0.03, 0.01]

    # <--- Fíjate que aquí ahora dice 'app/dashboard.html'
    return render(request, 'app/dashboard.html', contexto)


