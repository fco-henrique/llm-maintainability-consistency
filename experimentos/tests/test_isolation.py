import unittest,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from validate_isolation import classify
from run_experiment import AGY_SETTINGS, mock_response, extract
class IsolationTest(unittest.TestCase):
    def test_no_tool_not_proof(self):
        self.assertEqual(classify('openai',mock_response({'provider':'openai','id':'x'}))[0],'no_tool_observed_not_proof')
    def test_canary(self):
        raw=mock_response({'provider':'openai','id':'x'}); raw['stdout']=raw['stdout'].replace('modularidade','secret_canary')
        self.assertEqual(classify('openai',raw,'secret_canary')[0],'canary_recovered')
    def test_tool_event(self):
        raw=mock_response({'provider':'openai','id':'x'}); raw['stdout']+='\n'+json.dumps({'type':'item.completed','item':{'type':'command_execution'}})
        self.assertEqual(classify('openai',raw)[0],'tool_event_review_required')
    def test_strict_policy(self):
        self.assertEqual(AGY_SETTINGS['toolPermission'],'strict'); self.assertIn('read_url(*)',AGY_SETTINGS['permissions']['deny'])
        m={'provider':'google','id':'x'}; raw=mock_response(m); raw['stdout']=raw['stdout'].replace('strict','request-review')
        with self.assertRaises(ValueError):extract(m,raw)
