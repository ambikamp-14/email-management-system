from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.core.mail import send_mail
from django.db.models import Q
from .forms import RegistrationForm

from .models import Email, Contact
from .forms import ComposeEmailForm, ContactForm


# -------------------------
# REGISTRATION
# -------------------------

def register(request):

    if request.method == 'POST':

        form = RegistrationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            messages.success(
                request,
                'Welcome! Your account has been created.'
            )

            return redirect('dashboard')

    else:

        form = RegistrationForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )


# -------------------------
# DASHBOARD
# -------------------------

@login_required
def dashboard(request):

    user_emails = Email.objects.filter(owner=request.user)

    inbox_count = user_emails.filter(
        folder='inbox'
    ).count()

    sent_count = user_emails.filter(
        folder='sent'
    ).count()

    draft_count = user_emails.filter(
        folder='drafts'
    ).count()

    unread_count = user_emails.filter(
        folder='inbox',
        read=False
    ).count()

    starred_count = user_emails.filter(
        starred=True
    ).count()

    recent_emails = user_emails.exclude(
        folder='trash'
    ).order_by('-created_at')[:5]

    context = {
        'inbox_count': inbox_count,
        'sent_count': sent_count,
        'draft_count': draft_count,
        'unread_count': unread_count,
        'starred_count': starred_count,
        'recent_emails': recent_emails,
    }

    return render(
        request,
        'dashboard.html',
        context
    )


# -------------------------
# EMAIL FOLDERS
# -------------------------

@login_required
def email_list(request, folder):

    valid_folders = [
        'inbox',
        'sent',
        'drafts',
        'archive',
        'trash',
    ]

    if folder not in valid_folders:
        return redirect('dashboard')

    emails = Email.objects.filter(
        owner=request.user,
        folder=folder
    )

    search_query = request.GET.get('q', '')

    if search_query:

        emails = emails.filter(
            Q(subject__icontains=search_query)
            | Q(sender__icontains=search_query)
            | Q(recipient__icontains=search_query)
            | Q(body__icontains=search_query)
        )

    context = {
        'emails': emails,
        'folder': folder,
        'search_query': search_query,
    }

    return render(
        request,
        'email_list.html',
        context
    )


# -------------------------
# STARRED EMAILS
# -------------------------

@login_required
def starred_emails(request):

    emails = Email.objects.filter(
        owner=request.user,
        starred=True
    ).exclude(folder='trash')

    return render(
        request,
        'email_list.html',
        {
            'emails': emails,
            'folder': 'starred',
        }
    )


# -------------------------
# COMPOSE EMAIL
# -------------------------

@login_required
def compose_email(request):

    if request.method == 'POST':

        form = ComposeEmailForm(request.POST)

        action = request.POST.get('action', 'send')

        if form.is_valid():

            email = form.save(commit=False)

            email.owner = request.user

            email.sender = request.user.email

            if not email.sender:
                email.sender = (
                    request.user.username
                    + '@example.com'
                )

            if action == 'draft':

                email.folder = 'drafts'

                email.save()

                messages.success(
                    request,
                    'Email saved as draft.'
                )

                return redirect('drafts')

            email.folder = 'sent'

            email.save()

            # Development email backend prints email
            # content to the terminal.

            try:

                send_mail(
                    subject=email.subject,
                    message=email.body,
                    from_email=None,
                    recipient_list=[email.recipient],
                    fail_silently=False,
                )

                messages.success(
                    request,
                    'Email processed successfully.'
                )

            except Exception as e:

                messages.warning(
                    request,
                    'Email saved in Sent. Email delivery '
                    'is not configured yet.'
                )

            return redirect('sent')

    else:

        form = ComposeEmailForm()

    return render(
        request,
        'compose.html',
        {'form': form}
    )


# -------------------------
# EMAIL DETAILS
# -------------------------

@login_required
def email_detail(request, email_id):

    email = get_object_or_404(
        Email,
        id=email_id,
        owner=request.user
    )

    if email.folder == 'inbox':

        email.read = True

        email.save(update_fields=['read'])

    return render(
        request,
        'email_detail.html',
        {'email': email}
    )


# -------------------------
# STAR / UNSTAR
# -------------------------

@login_required
def toggle_star(request, email_id):

    email = get_object_or_404(
        Email,
        id=email_id,
        owner=request.user
    )

    email.starred = not email.starred

    email.save(update_fields=['starred'])

    return redirect(request.META.get(
        'HTTP_REFERER',
        'dashboard'
    ))


# -------------------------
# ARCHIVE EMAIL
# -------------------------

@login_required
def archive_email(request, email_id):

    email = get_object_or_404(
        Email,
        id=email_id,
        owner=request.user
    )

    email.folder = 'archive'

    email.save(update_fields=['folder'])

    messages.success(
        request,
        'Email archived.'
    )

    return redirect(request.META.get(
        'HTTP_REFERER',
        'dashboard'
    ))


# -------------------------
# MOVE TO TRASH
# -------------------------

@login_required
def delete_email(request, email_id):

    email = get_object_or_404(
        Email,
        id=email_id,
        owner=request.user
    )

    email.folder = 'trash'

    email.save(update_fields=['folder'])

    messages.success(
        request,
        'Email moved to trash.'
    )

    return redirect(request.META.get(
        'HTTP_REFERER',
        'dashboard'
    ))


# -------------------------
# RESTORE EMAIL
# -------------------------

@login_required
def restore_email(request, email_id):

    email = get_object_or_404(
        Email,
        id=email_id,
        owner=request.user,
        folder='trash'
    )

    email.folder = 'inbox'

    email.save(update_fields=['folder'])

    messages.success(
        request,
        'Email restored.'
    )

    return redirect('trash')


# -------------------------
# PERMANENT DELETE
# -------------------------

@login_required
def permanent_delete(request, email_id):

    email = get_object_or_404(
        Email,
        id=email_id,
        owner=request.user,
        folder='trash'
    )

    email.delete()

    messages.success(
        request,
        'Email permanently deleted.'
    )

    return redirect('trash')


# -------------------------
# CONTACTS
# -------------------------

@login_required
def contacts(request):

    contact_list = Contact.objects.filter(
        owner=request.user
    )

    if request.method == 'POST':

        form = ContactForm(request.POST)

        if form.is_valid():

            contact = form.save(commit=False)

            contact.owner = request.user

            contact.save()

            messages.success(
                request,
                'Contact added successfully.'
            )

            return redirect('contacts')

    else:

        form = ContactForm()

    context = {
        'contacts': contact_list,
        'form': form,
    }

    return render(
        request,
        'contacts.html',
        context
    )


# -------------------------
# DELETE CONTACT
# -------------------------

@login_required
def delete_contact(request, contact_id):

    contact = get_object_or_404(
        Contact,
        id=contact_id,
        owner=request.user
    )

    contact.delete()

    messages.success(
        request,
        'Contact deleted.'
    )

    return redirect('contacts')


# -------------------------
# PROFILE
# -------------------------

@login_required
def profile(request):

    return render(
        request,
        'profile.html'
    )


# -------------------------
# LOGOUT
# -------------------------

@login_required
def logout_view(request):

    logout(request)

    return redirect('login')