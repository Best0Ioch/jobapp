from django.contrib import admin
from django.template.defaultfilters import title

from app.models import JobPost, Location, Author, Skills


# Register your models here.


class JobAdmin(admin.ModelAdmin):
    list_display = ('__str__','title', 'salary','date')
    list_filter = ('date','salary','expiry')
    search_fields = ('title','salary')
    search_help_text = 'Write in your query and hit enter'
    # fields = (('title','salary'),'expiry')
    # exclude = ('salary',)
    fieldsets = (
        ('Basic Information', {
         'fields':('title', 'description')
        }),
        ('More Information', {
            'classes': ('collapse','wide'),
            'fields': (('expiry', 'salary'),'slug')
        }),
    )



admin.site.register(JobPost)
admin.site.register(Location)
admin.site.register(Author)
admin.site.register(Skills)