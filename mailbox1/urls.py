from django.urls import path
from . import views

urlpatterns = [

    path('', views.dashboard, name='dashboard'),

    path('register/', views.register, name='register'),

    path('inbox/', views.email_list, {'folder': 'inbox'}, name='inbox'),

    path('sent/', views.email_list, {'folder': 'sent'}, name='sent'),

    path('drafts/', views.email_list, {'folder': 'drafts'}, name='drafts'),

    path('archive/', views.email_list, {'folder': 'archive'}, name='archive'),

    path('trash/', views.email_list, {'folder': 'trash'}, name='trash'),

    path('starred/', views.starred_emails, name='starred'),

    path('compose/', views.compose_email, name='compose'),

    path('email/<int:email_id>/', views.email_detail, name='email_detail'),

    path('star/<int:email_id>/', views.toggle_star, name='toggle_star'),

    path('archive/<int:email_id>/', views.archive_email, name='archive_email'),

    path('delete/<int:email_id>/', views.delete_email, name='delete_email'),

    path('restore/<int:email_id>/', views.restore_email, name='restore_email'),

    path('permanent-delete/<int:email_id>/', views.permanent_delete, name='permanent_delete'),

    path('contacts/', views.contacts, name='contacts'),

    path('contacts/delete/<int:contact_id>/', views.delete_contact, name='delete_contact'),

    path('profile/', views.profile, name='profile'),

    path('logout/', views.logout_view, name='logout'),
]