from fastapi import FastAPI
from config import settings

app = FastAPI(title="NotebookUM API")

# Aquí es donde tus compañeros seguramente conectan los controladores
# Por ahora, con esto el servidor debería arrancar.