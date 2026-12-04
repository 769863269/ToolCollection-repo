# -*- coding: utf-8 -*-
"""重新生成 extera-plugins.json 索引。

用法：每次替换 plugins/ 下的插件文件（并把 __version__ 加一）后，跑一次：

    python update_index.py

脚本会从插件文件里 AST 解析元数据，自动计算 sha256 / size / updated_at，
保证索引和文件一致——不一致时客户端会拒绝安装。
"""
import ast
import datetime
import hashlib
import io
import json
import os

REPO = os.path.dirname(os.path.abspath(__file__))
PLUGIN_REL = os.path.join('plugins', 'ToolCollection', 'ToolCollection.plugin')
PLUGIN = os.path.join(REPO, PLUGIN_REL)
INDEX = os.path.join(REPO, 'extera-plugins.json')

# ↓ 第一次发布前把这两行改成你的信息
REPO_NAME = 'ToolCollection 插件仓库'
REPO_DESC = '实用功能插件：转发增强（原版/无引用/静默/编辑直发）、视频画质、滚动到媒体等。'
REPO_AUTHOR = '@Norden9527'
REPO_HOME = 'https://github.com/769863269/ToolCollection-repo'


def read_meta(path):
    src = io.open(path, encoding='utf-8').read()
    meta = {}
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            t = node.targets[0]
            if isinstance(t, ast.Name) and t.id.startswith('__') and t.id.endswith('__'):
                try:
                    meta[t.id] = ast.literal_eval(node.value)
                except Exception:
                    continue
    return meta


def main():
    if not os.path.isfile(PLUGIN):
        raise SystemExit('plugin not found: %s' % PLUGIN)
    raw = io.open(PLUGIN, 'rb').read()
    meta = read_meta(PLUGIN)
    for k in ('__id__', '__name__', '__version__'):
        if not meta.get(k):
            raise SystemExit('missing metadata %s in plugin file' % k)
    if not meta.get('__category__'):
        raise SystemExit('missing __category__ — catalog cards need it')
    entry = {
        'id': str(meta['__id__']),
        'name': str(meta['__name__']),
        'version': str(meta['__version__']),
        'description': str(meta.get('__description__', '')),
        'author': str(meta.get('__author__', '')),
        'icon': str(meta.get('__icon__', '')),
        'category': meta.get('__category__'),
        'app_version': str(meta.get('__app_version__', '')),
        'sdk_version': str(meta.get('__sdk_version__', '')),
        'file': PLUGIN_REL.replace('\\', '/'),
        'sha256': hashlib.sha256(raw).hexdigest(),
        'size': len(raw),
        'updated_at': datetime.datetime.fromtimestamp(
            os.path.getmtime(PLUGIN), datetime.timezone.utc
        ).strftime('%Y-%m-%dT%H:%M:%SZ'),
    }
    index = {
        'schema': 1,
        'name': REPO_NAME,
        'description': REPO_DESC,
        'author': REPO_AUTHOR,
        'homepage': REPO_HOME,
        'plugins': [entry],
    }
    txt = json.dumps(index, ensure_ascii=False, indent=2)
    io.open(INDEX, 'w', encoding='utf-8', newline='\n').write(txt + '\n')
    # 自检：重新读回，确认 sha256 / size 与文件一致
    back = json.loads(io.open(INDEX, encoding='utf-8').read())
    e = back['plugins'][0]
    assert e['sha256'] == hashlib.sha256(raw).hexdigest()
    assert e['size'] == len(raw)
    print('index written: %s' % INDEX)
    print('id=%s version=%s size=%d' % (e['id'], e['version'], e['size']))
    print('sha256=%s' % e['sha256'])
    print('updated_at=%s' % e['updated_at'])


if __name__ == '__main__':
    main()
