# Configuración de Variables de Entorno

## Para desarrollo local

1. Copia el archivo `.env.example` a `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edita el archivo `.env` y configura tus credenciales:
   ```
   MONGODB_URI=tu_uri_de_mongodb_aqui
   DB_NAME=tu_nombre_de_base_de_datos
   ```

## Para producción en Vercel

### Opción 1: Mediante la interfaz web de Vercel

1. Ve a tu proyecto en [Vercel Dashboard](https://vercel.com/dashboard)
2. Selecciona tu proyecto
3. Ve a **Settings** → **Environment Variables**
4. Añade las siguientes variables:
   - **Variable Name**: `MONGODB_URI`
   - **Value**: Tu URI de MongoDB Atlas (ejemplo: `mongodb+srv://usuario:contraseña@cluster.mongodb.net/?retryWrites=true&w=majority`)
   - **Environment**: Selecciona Production, Preview, y Development según necesites
   
   - **Variable Name**: `DB_NAME`
   - **Value**: El nombre de tu base de datos (ejemplo: `mahoraga`)
   - **Environment**: Selecciona Production, Preview, y Development según necesites

5. Haz clic en **Save**
6. Redespliega tu aplicación para que los cambios surtan efecto

### Opción 2: Mediante Vercel CLI

```bash
# Instala Vercel CLI si no lo tienes
npm i -g vercel

# Añade las variables de entorno
vercel env add MONGODB_URI
# Pega tu URI cuando te lo pida y selecciona los entornos

vercel env add DB_NAME
# Ingresa el nombre de tu base de datos

# Redespliega
vercel --prod
```

## Notas importantes

⚠️ **Seguridad**:
- NUNCA subas el archivo `.env` a GitHub
- El archivo `.env` ya está incluido en `.gitignore`
- Comparte únicamente el archivo `.env.example` en el repositorio
- Cada desarrollador debe crear su propio archivo `.env` localmente

✅ **Verificación**:
- Después de configurar las variables, reinicia tu aplicación local
- Verifica que la conexión a MongoDB funcione correctamente
- En Vercel, revisa los logs del deployment para confirmar la conexión exitosa
