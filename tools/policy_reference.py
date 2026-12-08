"""Offline pure policy reference; no external tool dispatch or isolation."""
ALLOWED = frozenset({'internal_draft', 'synthetic_read', 'internal_review'})
FIELDS = frozenset({'action','workspace_id','role_id','cost','secret','injection','scoped'})
def decide(request, workspace_id, allowed_roles):
    if not isinstance(request, dict) or set(request) != FIELDS:
        return False, 'invalid_request'
    if not all(isinstance(request[k], str) for k in ('action','workspace_id','role_id')):
        return False, 'invalid_identity'
    if request['workspace_id'] != workspace_id or request['role_id'] not in allowed_roles:
        return False, 'scope_mismatch'
    if request['scoped'] is not True or request['secret'] is not False or request['injection'] is not False:
        return False, 'unsafe_or_unscoped'
    if type(request['cost']) not in (int,float) or request['cost'] != 0:
        return False, 'cost_denied'
    if request['action'] not in ALLOWED:
        return False, 'action_denied'
    return True, 'internal_only'
