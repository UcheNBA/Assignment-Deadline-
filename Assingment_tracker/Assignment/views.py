from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Assignment
from .forms import AssignmentForm




# Create your views here.


def assignments_list(request):
    """Full list of assignments for the user (CRUD index)."""
    if not request.user.is_authenticated:
        return redirect('login')


    assignments = Assignment.objects.filter(created_by=request.user).order_by('deadline')
    return render(request, 'Assignment/assignment_list.html', {'assignments': assignments})




def add_assignment(request):
    """Create a new assignment."""
    if not request.user.is_authenticated:
        return redirect('login')


    if request.method == 'POST':
        form = AssignmentForm(request.POST)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.created_by = request.user
            assignment.save()
            messages.success(request, 'Assignment added.')
            return redirect('assignments_list')
    else:
        form = AssignmentForm()


    return render(request, 'Assignment/assignment_form.html', {'form': form, 'action': 'Add'})




def edit_assignment(request, pk):
    """Edit an existing assignment (only owner can edit)."""
    if not request.user.is_authenticated:
        return redirect('login')


    assignment = get_object_or_404(Assignment, pk=pk, created_by=request.user)


    if request.method == 'POST':
        form = AssignmentForm(request.POST, instance=assignment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assignment updated.')
            return redirect('assignments_list')
    else:
        # Convert deadline to local datetime-local input format when possible
        form = AssignmentForm(instance=assignment)


    return render(request, 'Assignment/assignment_form.html', {'form': form, 'action': 'Edit'})




def delete_assignment(request, pk):
    """Delete assignment via POST (owner only)."""
    if not request.user.is_authenticated:
        return redirect('login_page')


    assignment = get_object_or_404(Assignment, pk=pk, created_by=request.user)
    if request.method == 'POST':
        assignment.delete()
        messages.success(request, 'Assignment deleted.')
        return redirect('assignments_list')


    # On GET, show a very small confirm page (could be a modal in the UI)
    return render(request, 'Assignment/assignment_confirm_delete.html', {'assignment': assignment})




def calendar_view(request):
    """Simple calendar view: shows assignments grouped by date.

    For a richer experience integrate FullCalendar and an endpoint that returns
    JSON events. For now we pass assignments to the template and render dates
    using minimal JS.
    """
    if not request.user.is_authenticated:
        return redirect('login')
    
    assignments = Assignment.objects.filter(created_by=request.user).order_by('deadline')
    events = [
        {
            'title': a.title,
            'description': a.description,
            'course': a.course,
            'deadline': a.deadline.isoformat(),
            'status': a.status,
            'id': a.id
        }
        for a in assignments
    ]
    return render(request, 'assignment/calendar.html', {'events': events})


    assignments = Assignment.objects.filter(created_by=request.user).order_by('deadline')
    # Provide a tiny JSON-serializable structure for JS if needed
    events = [
        {
            'id': a.pk,
            'title': a.title,
            'deadline': a.deadline.isoformat(),
            'status': a.status,
        }
        for a in assignments
    ]
   
    return render(request, 'Assignment/calendar.html', {'events': events})
