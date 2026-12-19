FROM jekyll/builder:4.2.2 AS build

WORKDIR /tmp
COPY Gemfile Gemfile.lock ./
RUN bundle install

FROM jekyll/jekyll:4.2.2

COPY --from=build /usr/gem /usr/gem

VOLUME /src
EXPOSE 4000

WORKDIR /src
ENTRYPOINT ["bundle", "exec", "jekyll", "serve", "--no-watch", "-H", "0.0.0.0"]
