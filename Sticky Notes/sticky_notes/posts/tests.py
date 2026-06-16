from django.test import TestCase
from django.urls import reverse
from .models import Post, Author

# Create your tests here.


class PostModelTest(TestCase):
    def setUp(self):
        # author object
        author = Author.objects.create(name='Test author')
        # post object for testing
        Post.objects.create(title='Test post',
                            content='This is a test post', author=author)

    def test_post_title(self):
        # test that a post object has the correct title
        post = Post.objects.get(id=1)
        self.assertEqual(post.title, 'Test post')

    def test_post_content(self):
        # test that a post has the correct content
        post = Post.objects.get(id=1)
        self.assertEqual(post.content, 'This is a test post')


class PostViewTest(TestCase):
    # @classmethod
    def setUp(cls):
        # author object
        author = Author.objects.create(name='Test author')
        # post object for testing
        Post.objects.create(
            title='Test post', content='This is a test post', author=author)

    def test_post_list_view(self):
        # test post list view
        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test post')

    def test_post_detail_view(self):
        post = Post.objects.get(id=1)
        response = self.client.get(
            reverse('post_details', args=[str(post.id)]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test post')
        self.assertContains(response, 'This is a test post')

    def test_create_post(self):
        # test create post
        author = Author.objects.create(name='Test author')
        data = {
            'title': 'new post', 'content': 'new content', 'author': author}
        response = self.client.post(
            reverse('post_create'), data)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'new post')
        self.assertContains(response, 'new content')

    def test_update_post(self):
        # test update post
        author = Author.objects.create(name='Test author')
        # post object for testing
        old_post = Post.objects.create(
            title='Test post', content='This is a test post', author=author)
        old_post.title = 'update post'
        old_post.content = 'update content'
        old_post.save()
        update = Post.objects.get(pk=old_post.pk)
        self.assertEqual(update.title, 'update post')
        self.assertEqual(update.content, 'update content')

    def test_delete_post(self):
        # author object
        author = Author.objects.create(name='Test author')
        # post object for testing
        post = Post.objects.create(
            title='Test post', content='This is a test post', author=author)
        post.delete()
        self.assertEqual(Post.objects.count(), 1)
