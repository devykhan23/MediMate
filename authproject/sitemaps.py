
from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class MediMateSitemap(Sitemap):

    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return ['home', 'login']

    def location(self, item):
        if item == 'home':
            return '/'

        return reverse('login')
