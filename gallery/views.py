from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from .forms import GalleryItemForm
from .models import GalleryItem


def gallery_list(view_request):
  """Відображення лише схвалених фото/відео учнів"""
  items = GalleryItem.objects.filter(is_approved=True).order_by("-created_at")
  return render(view_request, "gallery/gallery_list.html", {"items": items})


@login_required
def gallery_upload(view_request):
  """Додавання нових матеріалів будь-яким користувачем (з перевіркою)"""
  if view_request.method == "POST":
    form = GalleryItemForm(view_request.POST, view_request.FILES)
    if form.is_valid():
      item = form.save(commit=False)
      item.user = view_request.user
      item.is_approved = (
          False  # Потребує перевірки адміністратором або модератором
      )
      item.save()
      return redirect("gallery_list")
  else:
    form = GalleryItemForm()
  return render(view_request, "gallery/gallery_upload.html", {"form": form})