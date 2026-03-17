from django.shortcuts import render
import psutil
import platform

def monitor_sistema(request):

    try:
        cpu = psutil.cpu_percent(interval=1)

        memoria = psutil.virtual_memory()
        ram_total = round(memoria.total / (1024**3),2)
        ram_usada = round(memoria.used / (1024**3),2)
        ram_porcentaje = memoria.percent

        disco = psutil.disk_usage('/')
        disco_total = round(disco.total / (1024**3),2)
        disco_usado = round(disco.used / (1024**3),2)
        disco_libre = round(disco.free / (1024**3),2)

        sistema = platform.system()
        nucleos = psutil.cpu_count()

    except Exception as e:
        cpu = ram_total = ram_usada = ram_porcentaje = "Error"
        disco_total = disco_usado = disco_libre = "Error"
        sistema = "Error"
        nucleos = "Error"

    datos = {
        'cpu': cpu,
        'ram_total': ram_total,
        'ram_usada': ram_usada,
        'ram_porcentaje': ram_porcentaje,
        'disco_total': disco_total,
        'disco_usado': disco_usado,
        'disco_libre': disco_libre,
        'sistema': sistema,
        'nucleos': nucleos
    }

    return render(request,'sistema/index.html',datos)