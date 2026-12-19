<!-- Generated from content/portfolio.yaml. Edit the YAML and run python build.py. -->
# 📁 ポートフォリオ

> [!TIP]
> {{ p.resumeNote }}

## 📝 技術記事
{% for group in p.articles %}

### {{ group.category }}
{% for item in group['items'] %}
- [{{ item.title }}]({{ item.url }})（{{ item.publisher }}、{{ item.date }}）{{ '  \n  ' ~ item.description if item.description is defined else '' }}
{% endfor %}
{% endfor %}

---

## 🎤 登壇実績

{{ p.talksIntro }}

{% for talk in p.talks %}
- [{{ talk.title }}]({{ talk.url }})（[{{ talk.event.title }}]({{ talk.event.url }}){{ '、' ~ talk.date if talk.date is defined else '' }}{{ '、[' ~ talk.video.title ~ '](' ~ talk.video.url ~ ')' if talk.video is defined else '' }}）{{ '  ' }}
  {{ talk.description }}
{% endfor %}

---

## 👨‍💻 OSS活動

{{ p.ossIntro }}
{% for group in p.projects %}

### {{ group.label }}
{% if group.intro is defined %}

{{ group.intro }}
{% endif %}
{% for project in group['items'] %}

### [{{ project.title }}]({{ project.url }})

> {{ project.tagline | replace('\n', '  \n> ') }}

{{ project.description }}

- **使用言語**: {{ project.languages | join('、') }}
{% if project.features is defined %}
- **主な特徴**: {{ project.features }}
{% endif %}
{% for link in project.get('links', []) %}
- **{{ link.label }}**: [{{ link.title }}]({{ link.url }})
{% endfor %}
{% if project.example is defined %}
<br>

{{ project.example.note }}
> [{{ project.example.title }}]({{ project.example.url }})
> {{ project.example.description }}

<br>
{% else %}
<br><br>
{% endif %}
{% endfor %}
{% endfor %}
