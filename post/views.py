from django.shortcuts import redirect, render

from .models import BeforeAfter, Testimonial


def home(request):
    testimonial_errors = []
    testimonial_data = {'name': '', 'comment': '', 'rating': ''}

    if request.method == 'POST' and request.POST.get('form_type') == 'testimonial':
        name = request.POST.get('name', '').strip()
        rating = request.POST.get('rating')
        comment = request.POST.get('comment', '').strip()

        testimonial_data = {'name': name, 'comment': comment, 'rating': rating}

        if not name:
            testimonial_errors.append('Name is required.')
        if not rating:
            testimonial_errors.append('Rating is required.')
        if not comment:
            testimonial_errors.append('Comment is required.')

        try:
            rating_value = int(rating) if rating else None
        except (TypeError, ValueError):
            rating_value = None
            testimonial_errors.append('Rating must be a number between 1 and 5.')

        if rating_value and not 1 <= rating_value <= 5:
            testimonial_errors.append('Rating must be between 1 and 5.')

        if not testimonial_errors:
            Testimonial.objects.create(
                name=name,
                rating=rating_value,
                comment=comment,
            )
            return redirect('home')

    before_after_items = (
        BeforeAfter.objects.filter(is_active=True)
        .order_by('order', '-created_at')
    )
    testimonials = Testimonial.objects.filter(is_published=True).order_by('-created_at')[:6]
    return render(
        request,
        'post/home.html',
        {
            'before_after_items': before_after_items,
            'testimonials': testimonials,
            'testimonial_errors': testimonial_errors,
            'testimonial_data': testimonial_data,
        },
    )