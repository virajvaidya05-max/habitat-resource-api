from validation import number

def calculate(data):
    inventory = number(data['inventory_kg'], 'inventory_kg')
    consumption = number(data['daily_use_kg'], 'daily_use_kg')
    recovery = number(data['recovery_fraction'], 'recovery_fraction')
    days = number(data['days'], 'days')
    if recovery > 1:
        raise ValueError('recovery_fraction cannot exceed 1')
    net = consumption * (1 - recovery)
    remaining = inventory - net * days
    return {'net_daily_use_kg': round(net, 4), 'remaining_kg': round(max(0, remaining), 4),
            'shortfall_kg': round(max(0, -remaining), 4)}
