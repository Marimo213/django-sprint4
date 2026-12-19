import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

ID = models.BigAutoField(
    auto_created=True, primary_key=True, serialize=False, verbose_name='ID'
)
PUBLISHED = models.BooleanField(
    default=True, verbose_name='Опубликовано',
    help_text='Снимите галочку, чтобы скрыть публикацию.'
)
CREATED = models.DateTimeField(auto_now_add=True, verbose_name='Добавлено')


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', ID.clone()),
                ('is_published', PUBLISHED.clone()),
                ('created_at', CREATED.clone()),
                ('title', models.CharField(
                    max_length=256, verbose_name='Заголовок')),
                ('description', models.TextField(verbose_name='Описание')),
                ('slug', models.SlugField(
                    unique=True, verbose_name='Идентификатор',
                    help_text='Идентификатор страницы для URL; разрешены '
                              'символы латиницы, цифры, дефис и '
                              'подчёркивание.')),
            ],
            options={
                'verbose_name': 'категория',
                'verbose_name_plural': 'Категории',
                'ordering': ('created_at',),
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Location',
            fields=[
                ('id', ID.clone()),
                ('is_published', PUBLISHED.clone()),
                ('created_at', CREATED.clone()),
                ('name', models.CharField(
                    max_length=256, verbose_name='Название места')),
            ],
            options={
                'verbose_name': 'местоположение',
                'verbose_name_plural': 'Местоположения',
                'ordering': ('created_at',),
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Post',
            fields=[
                ('id', ID.clone()),
                ('is_published', PUBLISHED.clone()),
                ('created_at', CREATED.clone()),
                ('title', models.CharField(
                    max_length=256, verbose_name='Заголовок')),
                ('text', models.TextField(verbose_name='Текст')),
                ('pub_date', models.DateTimeField(
                    verbose_name='Дата и время публикации',
                    help_text='Если установить дату и время в будущем — '
                              'можно делать отложенные публикации.')),
                ('image', models.ImageField(
                    blank=True, upload_to='post_images',
                    verbose_name='Фото')),
                ('author', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to=settings.AUTH_USER_MODEL,
                    verbose_name='Автор публикации')),
                ('category', models.ForeignKey(
                    null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    to='blog.category', verbose_name='Категория')),
                ('location', models.ForeignKey(
                    blank=True, null=True,
                    on_delete=django.db.models.deletion.SET_NULL,
                    to='blog.location', verbose_name='Местоположение')),
            ],
            options={
                'verbose_name': 'публикация',
                'verbose_name_plural': 'Публикации',
                'ordering': ('-pub_date',),
                'default_related_name': 'posts',
            },
        ),
        migrations.CreateModel(
            name='Comment',
            fields=[
                ('id', ID.clone()),
                ('text', models.TextField(verbose_name='Текст комментария')),
                ('created_at', CREATED.clone()),
                ('author', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to=settings.AUTH_USER_MODEL,
                    verbose_name='Автор комментария')),
                ('post', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to='blog.post', verbose_name='Публикация')),
            ],
            options={
                'verbose_name': 'комментарий',
                'verbose_name_plural': 'Комментарии',
                'ordering': ('created_at',),
                'default_related_name': 'comments',
            },
        ),
    ]
