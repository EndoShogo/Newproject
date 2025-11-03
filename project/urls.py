"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin    #管理サイトのビュー
from django.urls import path    #URLを定義するための関数「path」を使う準備

urlpatterns = [     #↓admin/にアクセスすると、admin.site.urlsが動作するようになる。
    path("admin/", admin.site.urls),    #管理サイトのURLセット ここのadmin/は、実際にURLにアクセスする際のパス部分
]   
