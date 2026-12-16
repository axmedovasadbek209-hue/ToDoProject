from django.contrib import admin
from django.utils.safestring import mark_safe
from django.utils.html import  format_html

# Register your models here.
from .models import User,EmailOTP
# admin.site.register(EmailOTP)


@admin.register(EmailOTP)
class EmailOTPAdmin(admin.ModelAdmin):

    list_display = ('email','otp', 'created_at')

    list_editable = ('otp',)


    list_filter = ('otp', 'created_at')

    list_per_page = 30

    date_hierarchy = 'created_at'


    save_on_top = True




@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'username', 'email', 'image', 'created_at')
    list_filter = ('full_name', 'username', 'email')
    date_hierarchy = 'created_at'

    search_help_text = 'username'
    readonly_fields = ('user_avatar_preview',)
    fields = ('user_avatar_preview','full_name', 'username', 'email', 'image','status')
    save_on_top = True

    list_editable = ('username', 'email')

    def user_avatar_preview(self, obj):
        if obj and obj.pk and obj.image:
            return format_html(
                '''
                <style>
                    .field-user_avatar_preview {{
                        background: transparent !important;
                        border: none !important;
                        box-shadow: none !important;
                    }}

                    .field-user_avatar_preview .readonly {{
                        background: transparent !important;
                        border: none !important;
                        box-shadow: none !important;
                        padding: 0 !important;
                    }}
                </style>

                <img src="{}" style="
                    width: 80px;
                    height: 80px;
                    border-radius: 50%;
                    object-fit: cover;
                    border: 3px solid #00bc8c;
                    display: block;
                ">
                ''',
                obj.image.url
            )

        return "Rasm yuklanmagan"

    user_avatar_preview.short_description = 'Foydalanuvchi rasmi'
