# minecraftWorldServer

Servidor de supervivencia para Minecraft Java y Bedrock con Paper 26.3, Geyser, Floodgate y ViaVersion. Usa 3 GB de memoria para Java y la semilla 20261218.

## Inicio

Instala Docker con Compose. Antes de iniciar, revisa la [licencia de Minecraft](https://aka.ms/MinecraftEULA). La configuración incluye EULA=TRUE. Ejecuta el servidor solo si aceptas la licencia.

```sh
git clone https://github.com/escalantedanny/minecraftWorldServer.git
cd minecraftWorldServer
./start
```

- `./start` inicia el servidor en segundo plano. Si Docker está cerrado, intenta abrir Docker Desktop.
- `docker compose logs --tail 80 minecraft` muestra el registro.
- `python3 verificar.py` comprueba Java y la señalización TCP de Bedrock. Para probar UDP, entra desde Bedrock.
- `./stop` guarda y detiene el servidor.

## Conexiones

Usa la IP local del equipo con TCP 25565 para Java y TCP y UDP 19132 para Bedrock. Después del primer inicio, detén el servidor y revisa `data/plugins/Geyser-Spigot/config.yml`. Configura `java.auth-type` como `floodgate` y añade la IP local del equipo a `bedrock.signaling.advertise-addresses`. Para acceso externo, añade también el dominio público y configura el reenvío de puertos del router. Reinicia con `./start`.

El servidor admite jugadores autenticados sin lista de invitados. Para restringirlo, configura ENABLE_WHITELIST en "TRUE" en environment y agrega jugadores con `docker compose exec minecraft rcon-cli whitelist add Nombre`.

## Trasladar el mundo

El repositorio excluye `data/`. Un clon sin respaldo genera un mundo nuevo. Ejecuta `./backup` para guardar una copia privada del mundo, los plugins y sus configuraciones. Con el servidor activo, el script pausa los guardados automáticos mientras copia el mundo. Para una copia completa sin escrituras de plugins, ejecuta primero `./stop`.

Transfiere el archivo por un medio privado. En un clon nuevo ejecuta `./restore ruta/al/respaldo.tar.gz` antes de iniciar. Revisa las direcciones de Geyser si cambias de equipo. Los respaldos contienen credenciales y datos de jugadores. No los publiques.
