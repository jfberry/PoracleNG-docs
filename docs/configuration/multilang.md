# Multi-Language

PoracleNG supports multiple languages for pokemon names, move names, and other game data. Users can switch between available languages.

## Default Language

Set the default locale for all users:

```toml
[general]
locale = "en"                            # Default locale (en, fr, de, it, ru, etc.)
```

## Secondary Language

A secondary language can be configured for alternative translations in DTS templates (useful for providing English names for web links alongside localized names):

```toml
[locale]
language = "en"                          # Secondary language for {{alt}} variables
```

## Available Languages

Configure which languages users can switch between with the `!language` command. Each language can have its own command keywords:

```toml
[general.available_languages.en]
poracle = "poracle"
help = "help"

[general.available_languages.de]
poracle = "dasporacle"
help = "hilfe"

[general.available_languages.fr]
poracle = "poracle"
help = "aide"
```

When configured, users can switch with:

=== "Discord"

    ```
    !language de
    ```

=== "Telegram"

    ```
    /language de
    ```

!!! note "Replies aren't fully translated in every language"
    How much of the bot's own text is translated varies by language. German is the most complete. Anything without a translation is shown in English. English command words always work alongside the translated ones. Translated option words (such as `niveau:` for `level:`) are only understood from users whose own language is set to that language.

The [User Guide](../userguide/index.md) is also available in French, German and Spanish, from the language menu at the top of the page.

## Custom Translations

Override or add translations by placing a `custom.<lang>.json` file in `config/`:

```
config/custom.en.json
config/custom.de.json
```

These are merged with the built-in translations from `resources/`.

### Renaming Slash Commands

Slash command and option names come from the `slash.cmd.*` and `slash.opt.*` keys, so you can rename them in `custom.en.json`:

```json
{
  "slash.opt.raid.boss": "pokemon"
}
```

This works fully only on `develop`. In 5.4.0 and earlier the new name was registered with Discord, but the option was then ignored. Names must be valid for Discord: up to 32 lowercase letters, digits, `_` or `-`.

## Locale Formatting

Control date and time display format:

```toml
[locale]
timeformat = "en-gb"                     # Locale for date/time formatting
time = "LTS"                             # Time format
date = "L"                               # Date format
address_format = ""                      # Empty = country-idiomatic address; see [locale] reference
```
