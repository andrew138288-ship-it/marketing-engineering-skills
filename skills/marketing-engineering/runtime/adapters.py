"""Explicit host-provided read/draft adapters; no external mutation transport."""
import json
from dataclasses import dataclass

CATALOG = {
 'cangjie':('strategy','draft'), 'marketingskills':('strategy','draft'),
 'yichen-research':('research','read'), 'viral-topic-distill':('content','read'),
 'reverse-engineer-marketing':('research','read'), 'ai-search-visibility':('search','read'),
 'hyperframes':('content','draft'), 'postiz':('content','draft'),
 'chatwoot':('retention','read'), 'dub':('analytics','read')}
@dataclass(frozen=True)
class Binding:
    handler: object
    mode: str
    projects: frozenset

class AdapterRegistry:
    def __init__(self): self.bindings={}
    def bind(self,name,handler,*,mode,projects):
        if name not in CATALOG or mode not in ('mock','live') or not callable(handler): raise ValueError('invalid binding')
        if isinstance(projects,str) or not projects or any(not isinstance(p,str) or not p.strip() for p in projects): raise ValueError('invalid projects')
        self.bindings[name]=Binding(handler,mode,frozenset(projects))
    def invoke(self,name,*,project,campaign,agent,operation,payload,mode='mock'):
        if name not in CATALOG or mode not in ('mock','live') or not all(isinstance(x,str) and x.strip() for x in (project,campaign)) or not isinstance(payload,dict): raise ValueError('invalid request')
        request=json.loads(json.dumps(payload,allow_nan=False))
        result=dict(adapter=name,project_id=project,campaign_id=campaign,mode=mode,external_mutation=False)
        def finish(state,reason,**extra): return dict(result,state=state,reason=reason,**extra)
        if CATALOG[name]!=(agent,operation): return finish('blocked','operation_not_allowed')
        if any(request.get(k,v)!=v for k,v in [('project_id',project),('campaign_id',campaign)]): return finish('blocked','scope_mismatch')
        binding=self.bindings.get(name)
        if not binding: return finish('blocked','connector_missing')
        if project not in binding.projects: return finish('blocked','project_not_authorized')
        if mode!=binding.mode: return finish('blocked','mode_mismatch')
        try:
            response=binding.handler(dict(project_id=project,campaign_id=campaign,operation=operation,payload=request))
            if not isinstance(response,dict) or 'data' not in response or (mode=='live' and not isinstance(response.get('receipt'),str)) or (mode=='live' and not response['receipt'].strip()): return finish('failed','invalid_response')
            response=json.loads(json.dumps(response,allow_nan=False))
        except Exception: return finish('failed','handler_error')
        return finish('simulated' if mode=='mock' else 'completed','handler_returned',data=response['data'],receipt=response.get('receipt'))
