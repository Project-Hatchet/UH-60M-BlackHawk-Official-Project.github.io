FROM jekyll/builder:latest AS build

WORKDIR /tmp
COPY Gemfile Gemfile.lock ./
RUN bundle install

FROM jekyll/jekyll:latest

COPY --from=build /usr/local/bundle /usr/local/bundle

VOLUME /src
EXPOSE 4000

WORKDIR /src
ENTRYPOINT ["bundle", "exec", "jekyll", "serve", "--livereload", "-H", "0.0.0.0"]
