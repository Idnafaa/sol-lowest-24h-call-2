"""Solana 24-hour low forecast, emitted as one plain-text line.

Reasoning behind the call, in brief: today's session already traded
through $58.58, each recovery attempt has stalled at a lower high than
the one before, and a break of the round $58 level would likely trip
resting stops. That kind of cascade tends to travel until it reaches
a shelf where buyers previously stepped in, here around $56.49, so
the predicted low sits a little beneath that shelf.

Running this file writes the prediction sentence to entry.txt inside
whichever output directory the environment points at. Nothing else is
created, printed, or modified.
"""

import os


# The exact sentence handed to the judge. Wording, punctuation, and
# the em dash are deliberate; do not paraphrase or reflow it.
PREDICTION_SENTENCE = "$56.17 \u2014 SOL's 24h low: $58.58 already cracked today, lower highs cap every bounce, and stops under $58 cascade into the $56.49 shelf before buyers defend it."

# Environment variables consulted, in priority order, when deciding
# where entry.txt belongs. The final entry is the fallback location
# used when neither variable is set.
OUTPUT_ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
FALLBACK_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def resolve_output_dir(environ=None):
    """Return the directory that should receive the entry file.

    The first non-empty value among OUTPUT_ENV_KEYS wins; when the
    environment configures neither, the fallback directory is used.
    """
    env = os.environ if environ is None else environ
    for key in OUTPUT_ENV_KEYS:
        value = env.get(key)
        if value:
            return value
    return FALLBACK_OUTPUT_DIR


def emit_prediction():
    """Write the prediction sentence to entry.txt as UTF-8 bytes.

    The directory is created when missing so a fresh output location
    never causes a failure, and the file holds the sentence alone,
    with no trailing newline appended.
    """
    directory = resolve_output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    payload = PREDICTION_SENTENCE.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    return path


if __name__ == "__main__":
    emit_prediction()
