import unittest,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from run_experiment import extract,mock_response,parse,clean_env
class TestCLI(unittest.TestCase):
    def test_mock_both(self):
        for provider in ('openai','google'):
            m={'provider':provider,'id':'example'}
            self.assertEqual(parse(extract(m,mock_response(m))[0])['modularidade'],3)
    def test_tool_rejected(self):
        for provider,event in [('openai',{'type':'item.completed','item':{'type':'command_execution'}}),('google',{'event':'step_update','step_update':{'step_type':'tool','tool_name':'run_command'}})]:
            m={'provider':provider,'id':'example'}; r=mock_response(m);r['stdout']+='\n'+json.dumps(event)
            with self.assertRaises(ValueError):extract(m,r)
    def test_fallback_rejected(self):
        m={'provider':'google','id':'example'};r=mock_response(m);r['stdout']=r['stdout'].replace('"model": "example"','"model": "other"')
        with self.assertRaises(ValueError):extract(m,r)
    def test_exit_error(self):
        m={'provider':'openai','id':'example'};r=mock_response(m);r['returncode']=1
        with self.assertRaises(RuntimeError):extract(m,r)
    def test_keys_removed(self):
        self.assertNotIn('OPENAI_API_KEY',clean_env());self.assertNotIn('GEMINI_API_KEY',clean_env())

    def test_npm_manifest_entrypoint(self):
        import tempfile
        from unittest.mock import patch
        from run_experiment import npm_command
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)/'node_modules/@google/gemini-cli'
            (root/'bundle').mkdir(parents=True)
            (root/'bundle/cli.js').touch()
            (root/'package.json').write_text(json.dumps({'bin':{'gemini':'bundle/cli.js'}}))
            with patch('run_experiment.shutil.which',return_value='node'):
                self.assertEqual(npm_command('gemini',str(Path(d)/'gemini.cmd')),['node',str((root/'bundle/cli.js').resolve())])

    def test_agy_usage_and_missing_model(self):
        m={'provider':'google','id':'example'}
        r=mock_response(m); events=list(map(json.loads,r['stdout'].splitlines()))
        del events[0]['init']['model']; events[-1]['result']['usage']={'input_tokens':123,'output_tokens':20}
        r['stdout']='\n'.join(map(json.dumps,events))
        self.assertEqual(extract(m,r)[1:],({'input_tokens':123,'output_tokens':20},None))
    def test_agy_multiple_turns_rejected(self):
        m={'provider':'google','id':'example'}; r=mock_response(m)
        r['stdout']=r['stdout'].replace('"num_turns": 1','"num_turns": 2')
        with self.assertRaises(ValueError): extract(m,r)
