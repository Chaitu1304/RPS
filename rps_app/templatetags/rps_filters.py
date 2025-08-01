from django import template

register = template.Library()

@register.filter
def rps_emoji(value):
    emojis = {
        'Rock': '🪨',
        'Paper': '📄',
        'Scissors': '✂️',
    }
    return emojis.get(value.title(), '')
