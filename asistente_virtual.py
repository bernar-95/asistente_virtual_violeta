import pyttsx3
import speech_recognition as sr
import pywhatkit
import pyjokes
import webbrowser
import datetime
import wikipedia



#opciones de voz/ idima
id1 = r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-ES_HELENA_11.0'
id2 = r'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0'

# ecuchar el microfono y devuelve audio en texto
def transformar_audio_en_texto():
    #almacena el rocognicer en variable
    r = sr.Recognizer()
    # configura microfono
    with sr.Microphone() as origen:
        # 🔹 Ajustar automáticamente al ruido ambiente (reduce activaciones falsas)
        r.adjust_for_ambient_noise(origen, duration=1)
        #tiempo de espera
        r.pause_threshold =0.8

        #informar que comenzo la grabacion
        print("Iniciando grabacion...")

        #guardar lo que escucha
        audio = r.listen(origen)

        try:
            #buscar en google lo que escucha
            pedido = r.recognize_google(audio, language='es-mx')

            # prueba de que ingres y transforma el audio
            print(f'Dijiste : {pedido}')

            #devolver a pedido
            return pedido.lower()

        #en caso de que no comprenda el audio
        except sr.UnknownValueError:
            # prueba de que no comprendio audio
            print('No entendi')
            #devolver error

            return 'Sigo esperando'

        #en caso de no resolver el pedido
        except sr.RequestError :
            # prueba de que no comprendio audio
            print('No hay servicio')
            # devolver error

            return 'Sigo esperando'

        #error inesperado
        except:

            # prueba de que no comprendio audio
            print('Algo salio mal')
            # devolver error

            return 'Sigo esperando'

#funcion para la voz del asistente
def hablar(mensaje):
    #encender el motro pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('voice', id1)

    #pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

#informar el dia de la semana
def pedir_dia():
    #crear variable para hoy
    dia = datetime.date.today()
    print(dia)

    #crear variable para el dia de la semana
    dia_semana=dia.weekday()
    print(dia_semana)

    #diccionario con los dias
    calendario = {0:'Lunes',
                  1:'Martes',
                  2:'Miércoles',
                  3:'Jueves',
                  4:'Viernes',
                  5:'Sábado',
                  6:'Domingo'}

    # decir el dia de la semana
    hablar(f'Hoy es {calendario[dia_semana]}')

#pedir la hora
def pedir_hora():

    hora = datetime.datetime.now()
    hora =f'Hola Berna son las {hora.hour} horas con {hora.minute} minutos y {hora.second} segundos'
    print(hora)

    hablar(hora)

#saludo inicial
def saludo_inicial():

    #variable con datos de hora
    hora = datetime.datetime.now()
    if hora.hour < 6 or hora.hour > 20:
        momento = 'Buenas noches'
    elif 6 <= hora.hour < 13:
        momento = 'Buen dia'
    else:
        momento = 'Buenas tardes'


    #saludo
    hablar(f'Hola {momento}, soy violeta, tu asistente personal... Dime en que te puedo ayudar')

#funcion central del progrema
def pedir_cosas ():

    #saludo
    saludo_inicial()

    #variable para hacer funcionar el loop
    comenzar = True

    #loop central
    while comenzar:
        # activar microfono y guardar el pedido en un string
        pedido = transformar_audio_en_texto()

        # 🔹 Si no detectó nada (ruido o silencio), continuar escuchando
        if not pedido:
            continue

        # 🔹 Ignorar textos demasiado cortos (ej: "eh", "ah", ruido)
        if len(pedido.strip()) < 4:
            continue

        # 🔹 Activar solo si escucha la palabra clave "violeta"
        if 'violeta' in pedido:
            hablar("")  # 🔹 Confirma activación
        else:
            continue

        # 🔹 Quitar la palabra de activación del comando
        pedido = pedido.replace('violeta', '').strip()


        if 'abrir youtube' in pedido or 'abre youtube' in pedido:
            hablar('Abriendo youtube')
            webbrowser.open('https://www.youtube.com')
            continue
        elif 'abrir el navegador' in pedido:
            hablar('Abriendo navegador')
            webbrowser.open('https://www.google.com')
            continue
        elif 'qué día es hoy' in pedido:
            pedir_dia()
            continue
        elif 'qué hora es' in pedido:
            pedir_hora()
            continue
        elif 'busca en wikipedia' in pedido:

            hablar('Buscando en Wikipedia')

            pedido = pedido.lower()

            pedido = pedido.replace('hola violeta', '')
            pedido = pedido.replace('violeta', '')
            pedido = pedido.replace('busca en wikipedia', '')
            pedido = pedido.replace('buscar en wikipedia', '')
            pedido = pedido.replace('sobre', '')
            pedido = pedido.replace('sobre', '')
            pedido = pedido.strip()

            wikipedia.set_lang('es')

            try:
                resultado = wikipedia.summary(pedido, sentences=5)
                hablar('Wikipedia dice lo siguiente:')
                hablar(resultado)

            except wikipedia.exceptions.PageError:
                hablar('No encontré esa página en Wikipedia')

            except wikipedia.exceptions.DisambiguationError:
                hablar('Hay varios resultados para esa búsqueda, sé más específico')

            except:
                hablar('Ocurrió un error en la búsqueda')
                continue
        elif'busca en internet' in pedido:
            hablar('Buscando en internet')
            pywhatkit.search(pedido)
            pedido.replace('busca en internet', '')
            pedido.replace('buscar en internet', '')
            pedido.replace('Hola violeta', '')
            pedido.replace('violeta', '')
            pedido.replace('sobre', '')
            hablar('Esto encontre sobre tu busqueda')
            continue
        elif any(palabra in pedido for palabra in ['reproducir', 'reproduce','Reporduce']):

            hablar('Reproduciendo tu búsqueda')

            pedido = pedido.replace('reproducir', '')
            pedido = pedido.replace('reproduce', '')
            pedido = pedido.replace('violeta', '')
            pedido = pedido.strip()

            pywhatkit.playonyt(pedido)
            continue
        elif 'broma' in pedido or 'chiste' in pedido:
            hablar(pyjokes.get_joke(language='es'))
            continue

        elif 'adiós' in pedido or 'apágate' in pedido or 'desactívate' in pedido:
            hablar('Hasta pronto')
            break
pedir_cosas()