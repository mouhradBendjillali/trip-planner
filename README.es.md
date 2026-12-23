# trip-planner

[English](README.md) · [Français](README.fr.md) · **Español** · [日本語](README.ja.md) · [中文](README.zh-CN.md)

Skills de agente para **planificar un viaje de principio a fin**, empaquetadas como plugin para [Claude Code](https://claude.com/claude-code) y [Codex](https://developers.openai.com/codex): un cuestionario breve, el alojamiento adecuado en cada etapa, vuelos desde tu ciudad que encajan con tu forma de viajar y tu horario de trabajo, y una página del viaje con el presupuesto y un calendario de pagos.

| Skill | Qué hace |
|---|---|
| [`trip-brief`](skills/trip-brief/) | El punto de partida. Cuestionario (ciudad de origen, fechas, presupuesto, horario de trabajo, preferencias de alojamiento y de vuelo, liquidez), propuesta de itinerario; luego ejecuta las dos skills siguientes y arma la página del viaje. |
| [`stay-search`](skills/stay-search/) | Alojamiento en Airbnb y Booking.com. Pregunta primero el tipo (apartamento, hotel, casa de huéspedes o ryokan), conoce las normas locales de duración de estancia, compara con hoteles e indica la cancelación y el pago (ahora, más tarde o en el alojamiento). |
| [`flight-search`](skills/flight-search/) | Vuelos desde tu ciudad: sugerencias de ruta (sentido del recorrido, billete multidestino o solo ida), escalas y vuelos nocturnos según tus preferencias, comprobación de la zona horaria de trabajo, Kiwi y Google Flights, cuándo reservar, y seguimiento de precios con alertas de bajada. |
| [`monthly-mansion`](skills/monthly-mansion/) | Alquileres amueblados por meses en Japón (マンスリーマンション): lee las tarifas en japonés y convierte cada presupuesto en un precio total. |
| [`pet-travel`](skills/pet-travel/) | Viajar con un animal: requisitos de entrada de fuentes oficiales, calendario de preparación con fechas, políticas de las aerolíneas, alojamientos que admiten mascotas y coste total. |

## Instalación

**Claude Code** (plugin):

```
/plugin marketplace add mouhradBendjillali/trip-planner
/plugin install trip-planner@trip-planner
```

**Codex** (plugin):

```bash
codex plugin marketplace add mouhradBendjillali/trip-planner
```

Después ejecuta `codex`, abre `/plugins` e instala `trip-planner`. Abre una sesión nueva para usar las skills.

**Cualquier agente que lea carpetas `SKILL.md`** (copia manual):

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/* ~/.claude/skills/   # Claude Code
cp -r trip-planner/skills/* ~/.agents/skills/   # Codex
```

Requiere el servidor MCP de Playwright; `flight-search` también usa el servidor MCP de Kiwi.com (`https://mcp.kiwi.com`, sin clave). El servidor MCP de Airbnb ([`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb)) es opcional. Las skills se referencian entre sí: instálalas juntas.

Luego pide, por ejemplo, *«ayúdame a planificar 6 semanas en Japón en marzo saliendo de Madrid, presupuesto medio, trabajo en horario de Londres»*, o solo una parte: *«búscame un piso en Ari, Bangkok, para febrero, ~1.500 €/mes, con escritorio»*. Para llamar a una skill directamente: `/trip-planner:trip-brief` en Claude Code, `$trip-brief` en Codex.

## Idiomas

Las skills responden en el idioma en que escribes. Sus frases de activación cubren inglés, francés, español, japonés y chino; otros idiomas también funcionan, el agente se guía por el significado. Se agradecen contribuciones de traducciones y frases de activación.

## Scraping

Estas skills leen páginas públicas de Airbnb y Booking.com mediante un navegador, a escala personal. El `robots.txt` de Airbnb prohíbe su ruta de búsqueda, y las skills te preguntan antes de ignorarlo. Nunca reservan, escriben a un anfitrión ni envían formularios.

## Contribuir

Las issues y los pull requests son bienvenidos. Lee primero [CONTRIBUTING.md](CONTRIBUTING.md) (en inglés); los problemas de seguridad van por [SECURITY.md](SECURITY.md).

## Licencia

MIT
