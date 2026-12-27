import string

from balmono.font_builder import COLORED_ROLES, ROLES, role_glyph, theme_glyph
from balmono.syntax import ASCII, Rules, lexical_rules, number_rules
from balmono.themes import THEMES

KEYWORDS = """public private function return returns external type record object remote abstract client if else while panic check fail checkpanic continue break import as on resource listener const final typeof is lock annotation source worker parameter field isolated xmlns fork trap in foreach table key error let stream new readonly distinct from where select start flush default wait do transaction transactional commit retry rollback enum base16 base64 match conflict limit join outer equals order by ascending descending class configurable natural service var""".split()
TYPES = "int float string boolean decimal xml json handle any anydata never map future typedesc byte re".split()
CONSTANTS = "true false null".split()


def compile_rules(cmap: dict[int, str]) -> tuple[Rules, str]:
    rules = Rules(cmap)
    glyph = rules.glyph
    base = [glyph(character) for character in ASCII]
    features = rules.lines
    features.extend(["languagesystem DFLT dflt;", "languagesystem latn dflt;", f"@base = [{' '.join(base)}];"])
    for role in ("keyword", "accent"):
        features.append(f"@{role} = [{' '.join(role_glyph(name, role) for name in base)}];")
        features.append(f"lookup to_{role} {{ sub @base by @{role}; }} to_{role};")

    identifiers = {name for codepoint, name in cmap.items() if chr(codepoint).isidentifier() or chr(codepoint).isdigit()}
    identifiers.update((glyph("'"), glyph("\\")))
    for character in string.ascii_letters + string.digits + "_":
        identifiers.update(role_glyph(glyph(character), role) for role in ROLES)
    features.append(f"@ident = [{' '.join(sorted(identifiers))}];")
    features.append("lookup keep_glyph { sub @base by @base; } keep_glyph; lookup editing_context { sub @base @base' lookup keep_glyph; } editing_context;")
    calls = ["editing_context", *lexical_rules(rules)]
    for role, words in (("keyword", KEYWORDS), ("accent", TYPES), ("accent", CONSTANTS)):
        for word in words:
            sequence = [glyph(character) for character in word]
            marked = " ".join(f"{name}'" for name in sequence)
            lookup = f"word_{word}"
            features.append(f"lookup {lookup} {{ ignore sub @ident {marked}; ignore sub {marked} @ident; sub {' '.join(f'{name}\' lookup to_{role}' for name in sequence)}; }} {lookup};")
            calls.append(lookup)
    calls.extend(number_rules(rules))
    features.append(f"lookup operators {{ sub [{' '.join(glyph(character) for character in '=+-*/%<>!&|^~?:')}]' lookup to_keyword; }} operators;")
    calls.append("operators")
    callable_characters = [glyph(character) for character in string.ascii_letters + string.digits + "_"]
    callable_variants = [role_glyph(name, "function") for name in callable_characters]
    features.append(f"@callable = [{' '.join(callable_characters)}]; @callable_function = [{' '.join(callable_variants)}]; lookup call_spacing {{ rsub {glyph(' ')}' [{glyph('(')} {role_glyph(glyph(' '), 'function')}] by {role_glyph(glyph(' '), 'function')}; }} call_spacing; lookup function_names {{ rsub @callable' [{glyph('(')} {role_glyph(glyph(' '), 'function')} @callable_function] by @callable_function; }} function_names;")
    calls.extend(("call_spacing", "function_names"))
    features.append(f"feature ccmp {{ {' '.join(f'lookup {name};' for name in calls)} }} ccmp;")
    # Values between themes use the nearest one. When off, just the lookup that keeps editing stable remains.
    features.append("conditionset theme_off { THME 0 0.5; } theme_off;")
    features.append("variation ccmp theme_off { lookup editing_context; } ccmp;")
    for theme in range(2, len(THEMES) + 1):
        sources = " ".join(role_glyph(name, role) for role in COLORED_ROLES for name in base)
        targets = " ".join(theme_glyph(name, theme, role) for role in COLORED_ROLES for name in base)
        features.append(f"lookup recolor_{theme} {{ sub [{sources}] by [{targets}]; }} recolor_{theme};")
        features.append(f"conditionset theme_{theme} {{ THME {theme - 0.5} {min(theme + 0.5, len(THEMES))}; }} theme_{theme};")
        lookups = " ".join(f"lookup {name};" for name in (*calls, f"recolor_{theme}"))
        features.append(f"variation ccmp theme_{theme} {{ {lookups} }} ccmp;")
    return rules, "\n".join(features)
