import scrapy


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ["http://quotes.toscrape.com"]

    def parse(self, response):
        for quote in response.css("div.quote"):
            text = quote.css("span.text::text").get()
            author = quote.css("small.author::text").get()
            tags = quote.css("div.tags a.tag::text").getall()

            yield {"text": text, "author": author, "tags": tags}

            author_link = quote.css("small.author ~ a::attr(href)").get()
            if author_link:
                yield response.follow(author_link, self.parse_author)

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, self.parse)

    def parse_author(self, response):
        name = response.css("h3.author-title::text").get().strip()
        birthdate = response.css("span.author-born-date::text").get()
        location = response.css("span.author-born-location::text").get()

        yield {"author": name, "birthdate": birthdate, "location": location}
