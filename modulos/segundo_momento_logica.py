"""
Lógica del Segundo Momento: análisis de frecuencia de palabras e intersección entre fuentes.

Portado desde ProyectoTejerina (estadisticaModel.js) sin dependencias de UI.
"""

from __future__ import annotations

import re
import uuid
from collections import Counter
from dataclasses import dataclass, field
from enum import Enum
from typing import Iterable


# ── Fuentes de documento ──────────────────────────────────────────────────────

class FuenteDocumento(str, Enum):
    HUMANO = "Humano"
    CHATGPT = "ChatGPT"
    GEMINI = "Gemini"
    CLAUDE = "Claude"


FUENTES_VALIDAS = frozenset(f.value for f in FuenteDocumento)


def normalizar_fuente(fuente: str | FuenteDocumento) -> FuenteDocumento:
    if isinstance(fuente, FuenteDocumento):
        return fuente
    valor = fuente.strip()
    for opcion in FuenteDocumento:
        if opcion.value.lower() == valor.lower():
            return opcion
    raise ValueError(
        f"Fuente no válida: '{fuente}'. "
        f"Use una de: {', '.join(FUENTES_VALIDAS)}"
    )


# ── Stop words (español + inglés, alineado con Tejerina) ─────────────────────

STOPWORDS = frozenset({
    "a", "al", "ante", "bajo", "cabe", "con", "contra", "de", "del", "desde", "durante",
    "en", "entre", "hacia", "hasta", "mediante", "para", "por", "segun", "según", "sin",
    "so", "sobre", "tras", "versus", "via", "vía", "el", "él", "la", "los", "las",
    "un", "una", "unos", "unas",
    "y", "e", "o", "u", "pero", "mas", "más", "sino", "aunque", "porque", "pues", "que", "qué",
    "si", "sí",
    "yo", "tú", "tu", "ella", "ello", "nosotros", "nosotras", "vosotros", "vosotras",
    "ellos", "ellas", "mi", "mis", "mí", "tus", "su", "sus", "suyo", "suya", "suyos", "suyas",
    "mío", "mía", "míos", "mías", "tuyo", "tuya", "tuyos", "tuyas", "nuestro", "nuestra",
    "nuestros", "nuestras", "vuestro", "vuestra", "vuestros", "vuestras", "me", "te", "se",
    "nos", "os", "lo", "le", "les", "este", "esta", "está", "esto", "estos", "estas",
    "ese", "esa", "eso", "esos", "esas", "aquel", "aquella", "aquello", "aquellos", "aquellas",
    "alguno", "alguna", "algunos", "algunas", "ninguno", "ninguna", "ningunos", "ningunas",
    "otro", "otra", "otros", "otras", "todo", "toda", "todos", "todas", "poco", "poca",
    "pocos", "pocas", "mucho", "mucha", "muchos", "muchas", "demasiado", "demasiada",
    "demasiados", "demasiadas", "bastante", "bastantes", "cada", "alguien", "nadie",
    "como", "cómo", "cuando", "cuándo", "donde", "dónde", "quien", "quién", "quienes", "quiénes",
    "cual", "cuál", "cuales", "cuáles", "cuyo", "cuya", "cuyos", "cuyas", "cuanto", "cuánto",
    "cuanta", "cuánta", "cuantos", "cuántos", "cuantas", "cuántas", "no", "bien", "mal",
    "menos", "muy", "tan", "aun", "aún", "solo", "sólo", "ya", "ahora", "luego", "despues",
    "después", "ayer", "hoy", "mañana", "aqui", "aquí", "alli", "allí", "alla", "allá",
    "cerca", "lejos", "arriba", "abajo", "dentro", "fuera", "siempre", "nunca", "jamás", "jamas",
    "ser", "es", "son", "era", "eran", "fue", "fueron", "sea", "sean", "siendo", "sido",
    "estar", "está", "están", "estaba", "estaban", "estuvo", "estuvieron", "estando", "estado",
    "haber", "he", "has", "ha", "han", "hay", "había", "habían", "hubo", "hubieron", "habiendo", "habido",
    "hacer", "hace", "hacen", "hacía", "hacían", "hizo", "hicieron", "haciendo", "hecho",
    "tener", "tengo", "tiene", "tienen", "tenía", "tenían", "tuvo", "tuvieron", "teniendo", "tenido",
    "poder", "puedo", "puede", "pueden", "podía", "podían", "pudo", "pudieron", "podiendo", "podido",
    "querer", "quiero", "quiere", "quieren", "quería", "querían", "quiso", "quisieron",
    "decir", "digo", "dice", "dicen", "decía", "decían", "dijo", "dijeron", "dicho",
    "ir", "voy", "va", "van", "iba", "iban", "yendo", "ido",
    "ver", "veo", "ve", "ven", "veía", "veían", "vio", "vieron", "visto",
    "dar", "doy", "da", "dan", "daba", "daban", "dio", "dieron", "dado",
    "saber", "sé", "sabe", "saben", "sabía", "sabían", "supo", "supieron",
    "venir", "vengo", "viene", "vienen", "venía", "venían", "vino", "vinieron",
    "parecer", "parece", "parecen", "parecía", "parecían", "pareció", "parecieron",
    "llegar", "llega", "llegan", "llegaba", "llegaban", "llegó", "llegaron",
    "pasar", "pasa", "pasan", "pasaba", "pasaban", "pasó", "pasaron",
    "creer", "creo", "cree", "creen", "creía", "creían", "creyó", "creyeron",
    "deber", "debe", "deben", "debía", "debían", "debió", "debieron",
    "dejar", "deja", "dejan", "dejaba", "dejaban", "dejó", "dejaron",
    "hablar", "habla", "hablan", "hablaba", "hablaban", "habló", "hablaron",
    "llevar", "lleva", "llevan", "llevaba", "llevaban", "llevó", "llevaron",
    "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez",
    "primero", "segundo", "tercero", "bueno", "malo",
    "the", "a", "an", "and", "or", "but", "if", "because", "as", "until", "while", "of", "at",
    "by", "for", "with", "about", "against", "between", "into", "through", "during", "before",
    "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over",
    "under", "again", "further", "then", "once", "here", "there", "when", "where", "why",
    "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such",
    "nor", "not", "only", "own", "same", "so", "than", "too", "very", "can", "will",
    "just", "should", "now", "i", "you", "he", "she", "it", "we", "they", "my", "your",
    "his", "her", "its", "our", "their", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "am", "which", "who", "whom", "this", "that",
    "these", "those",
})

_PUNTUACION_RE = re.compile(
    r'[.,\/#!$%\^&\*;:{}=\-_`~()\"\'\?¡¿—–«»""…]'
)


# ── Estructuras de datos ──────────────────────────────────────────────────────

@dataclass
class PalabraFrecuencia:
    palabra: str
    frecuencia: int
    probabilidad: float


@dataclass
class DocumentoTexto:
    """Documento analizado con su fuente de origen."""

    nombre: str
    fuente: FuenteDocumento
    texto: str
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    frecuencias: dict[str, int] = field(default_factory=dict)
    total_palabras: int = 0
    top_palabras: list[PalabraFrecuencia] = field(default_factory=list)

    def analizar(
        self,
        *,
        filtrar_stopwords: bool = True,
        sensible_mayusculas: bool = False,
        top_n: int = 50,
    ) -> None:
        """Calcula frecuencias y guarda el ranking interno del documento."""
        conteo = contar_palabras(
            self.texto,
            filtrar_stopwords=filtrar_stopwords,
            sensible_mayusculas=sensible_mayusculas,
        )
        self.frecuencias = conteo["frecuencias"]
        self.total_palabras = conteo["total"]
        self.top_palabras = palabras_mas_comunes(self.frecuencias, n=top_n, total=conteo["total"])

    def vocabulario_ranking(self, top_n: int = 50) -> list[str]:
        """Palabras del ranking usadas para intersección (como el Top 50 de Tejerina)."""
        if self.top_palabras:
            return [p.palabra for p in self.top_palabras[:top_n]]
        return [p for p, _ in Counter(self.frecuencias).most_common(top_n)]


@dataclass
class DetalleInterseccion:
    palabra: str
    freq_promedio: float
    prob_promedio: float
    frecuencias_por_documento: dict[str, int] = field(default_factory=dict)


@dataclass
class ResultadoInterseccion:
    palabras: list[str]
    detalle: list[DetalleInterseccion]
    total_documentos: int
    top_n_consultado: int


@dataclass
class BibliotecaTextos:
    """Contenedor en memoria para documentos del Segundo Momento."""

    documentos: list[DocumentoTexto] = field(default_factory=list)

    def agregar(
        self,
        nombre: str,
        fuente: str | FuenteDocumento,
        texto: str,
        *,
        filtrar_stopwords: bool = True,
        sensible_mayusculas: bool = False,
        top_n: int = 50,
    ) -> DocumentoTexto:
        doc = DocumentoTexto(
            nombre=nombre,
            fuente=normalizar_fuente(fuente),
            texto=texto,
        )
        doc.analizar(
            filtrar_stopwords=filtrar_stopwords,
            sensible_mayusculas=sensible_mayusculas,
            top_n=top_n,
        )
        self.documentos.append(doc)
        return doc

    def eliminar(self, doc_id: str) -> bool:
        antes = len(self.documentos)
        self.documentos = [d for d in self.documentos if d.id != doc_id]
        return len(self.documentos) < antes

    def obtener(self, doc_id: str) -> DocumentoTexto | None:
        for doc in self.documentos:
            if doc.id == doc_id:
                return doc
        return None

    def listar_por_fuente(self, fuente: str | FuenteDocumento) -> list[DocumentoTexto]:
        fuente_norm = normalizar_fuente(fuente)
        return [d for d in self.documentos if d.fuente == fuente_norm]

    def vacia(self) -> bool:
        return len(self.documentos) == 0


# ── Funciones de procesamiento ────────────────────────────────────────────────

def limpiar_texto(
    texto: str,
    *,
    filtrar_stopwords: bool = True,
    sensible_mayusculas: bool = False,
) -> list[str]:
    """
    Normaliza un texto y devuelve la lista de tokens válidos.

    Replica la limpieza de calcWordFrequency en Tejerina:
    minúsculas (opcional), eliminación de puntuación, filtro de longitud y stopwords.
    """
    if not texto or not texto.strip():
        raise ValueError("El texto está vacío.")

    procesado = texto if sensible_mayusculas else texto.lower()
    procesado = _PUNTUACION_RE.sub(" ", procesado)
    palabras = [w for w in procesado.split() if len(w) > 1]

    if filtrar_stopwords:
        palabras = [
            w for w in palabras
            if w.lower() not in STOPWORDS and len(w) > 2
        ]

    return palabras


def contar_palabras(
    texto: str,
    *,
    filtrar_stopwords: bool = True,
    sensible_mayusculas: bool = False,
) -> dict:
    """
    Cuenta la frecuencia de cada palabra en un texto.

    Returns:
        dict con claves:
            - palabras: list[str] tokens procesados
            - frecuencias: dict[str, int]
            - total: int
    """
    palabras = limpiar_texto(
        texto,
        filtrar_stopwords=filtrar_stopwords,
        sensible_mayusculas=sensible_mayusculas,
    )
    frecuencias = dict(Counter(palabras))
    return {
        "palabras": palabras,
        "frecuencias": frecuencias,
        "total": len(palabras),
    }


def palabras_mas_comunes(
    frecuencias: dict[str, int],
    n: int = 15,
    *,
    total: int | None = None,
) -> list[PalabraFrecuencia]:
    """
    Devuelve las n palabras más frecuentes con su probabilidad P = f / N.
    """
    if not frecuencias:
        return []

    if total is None:
        total = sum(frecuencias.values())
    if total == 0:
        return []

    ranking = sorted(frecuencias.items(), key=lambda item: item[1], reverse=True)[:n]
    return [
        PalabraFrecuencia(
            palabra=palabra,
            frecuencia=freq,
            probabilidad=round(freq / total, 6),
        )
        for palabra, freq in ranking
    ]


def intersectar_palabras(
    documentos: Iterable[DocumentoTexto],
    *,
    top_n: int = 50,
) -> ResultadoInterseccion:
    """
    Intersección de vocabularios entre documentos (C = D1 ∩ D2 ∩ ... ∩ Dn).

    Usa el ranking top_n de cada documento, igual que findCommonWords en Tejerina.
    """
    docs = list(documentos)
    if len(docs) < 2:
        raise ValueError("Se necesitan al menos 2 documentos para intersectar palabras.")

    conjuntos = [
        {w.lower() for w in doc.vocabulario_ranking(top_n)}
        for doc in docs
    ]

    comunes = conjuntos[0].copy()
    for conjunto in conjuntos[1:]:
        comunes &= conjunto

    if not comunes:
        raise ValueError(
            f"No se encontraron palabras en común entre los documentos (top {top_n})."
        )

    detalle: list[DetalleInterseccion] = []
    for palabra in comunes:
        frecuencias_doc: dict[str, int] = {}
        probs: list[float] = []
        freqs: list[int] = []

        for doc in docs:
            freq = doc.frecuencias.get(palabra, doc.frecuencias.get(palabra.lower(), 0))
            frecuencias_doc[doc.nombre] = freq
            freqs.append(freq)
            if doc.total_palabras > 0:
                probs.append(freq / doc.total_palabras)

        detalle.append(
            DetalleInterseccion(
                palabra=palabra,
                freq_promedio=round(sum(freqs) / len(docs), 2),
                prob_promedio=round(sum(probs) / len(probs), 6) if probs else 0.0,
                frecuencias_por_documento=frecuencias_doc,
            )
        )

    detalle.sort(key=lambda item: item.prob_promedio, reverse=True)
    palabras_ordenadas = [item.palabra for item in detalle]

    return ResultadoInterseccion(
        palabras=palabras_ordenadas,
        detalle=detalle,
        total_documentos=len(docs),
        top_n_consultado=top_n,
    )


def comparar_fuentes(
    biblioteca: BibliotecaTextos,
    *,
    top_n: int = 50,
) -> ResultadoInterseccion:
    """
    Atajo para intersectar todos los documentos almacenados en la biblioteca.
    """
    return intersectar_palabras(biblioteca.documentos, top_n=top_n)
