"""Standalone synthetic portfolio demonstration."""
import json

import re

def plan(rows):
    result, skipped, seen = [], [], set()
    for row in rows:
        group = row.get('group','').strip(); email = row.get('email','').strip().lower()
        if not group or not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+',email):
            skipped.append({'row':row,'reason':'missing or invalid group/email'}); continue
        key = (group.casefold(),email)
        if key in seen:
            skipped.append({'row':row,'reason':'duplicate membership'}); continue
        seen.add(key); result.append({'group':group,'email':email})
    return {'memberships':result,'skipped':skipped}

def demo(): return plan([{'group':'Demo Alpha','email':'user@example.com'},{'group':'Demo Alpha','email':'USER@example.com'},{'group':'Demo Beta','email':''}])

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
