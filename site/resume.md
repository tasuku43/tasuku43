<!-- Generated from content/resume.yaml. Edit the YAML and run python build.py. -->
# 職務経歴書

## 基本情報

- 氏名: {{ r.name }}
- SNS:
{% for profile in r.profiles %}
  - [{{ profile.title }}]({{ profile.url }}){{ '（' ~ profile.note ~ '）' if profile.note is defined else '' }}
{% endfor %}

## 職務要約

{{ r.summary | join('\n\n') }}

## 主な実績
{% for group in r.achievements %}

### {{ group.category }}

{% for item in group['items'] %}
- {{ item | achievement }}
{% endfor %}
{% endfor %}

## 職務経歴
{% for job in r.experience %}

### {{ job.company }}: {{ job | period }}
{% if job.description is defined %}

{{ job.description }}
{% endif %}
{% for role in job.get('roles', []) %}

#### {{ role.team }}（{{ role | period }}）

{% if role.description is defined %}
{{ role.description }}
{% endif %}
{% for task in role.get('tasks', []) %}
- {{ task.text }}
{% for detail in task.get('details', []) %}
  - {{ detail }}
{% endfor %}
{% endfor %}
{% endfor %}
{% endfor %}

## スキル

{% for label, values in r.skills.items() %}
- {{ label }}: {{ values | join('、') }}
{% endfor %}

## 公開成果物

{{ r.portfolioNote }}
