<script lang="ts">
import { mapState, mapWritableState } from 'pinia';
import { watchDebounced } from '@vueuse/core';

import { homePageName } from '@/app/router/names';

import { useWordsStore } from '@/modules/vocabulary/store';

export default {
  props: {
    closeInput: {
      type: Function,
      required: true,
    },
    autoFocus: {
      type: Boolean,
      default: false,
    },
  },
  data() {
    return {
      search: '' as string | undefined,
      words: [] as string[],
    };
  },
  mounted() {
    watchDebounced(
      () => this.search,
      () => {
        this.words = this.userWords
          .filter((word) => {
            return (
              (typeof this.search === 'string' &&
                word.text
                  .toLocaleLowerCase()
                  .includes(this.search.toLocaleLowerCase())) ||
              !this.search
            );
          })
          .map((word) => word.text);
      },
      { debounce: 1000, maxWait: 5000 },
    );

    this.search = undefined;
  },
  computed: {
    ...mapWritableState(useWordsStore, ['wordsQueryParams']),
    ...mapState(useWordsStore, ['userWords']),
  },
  methods: {
    homeRedirect(item?: string) {
      if (item) this.search = item;
      this.wordsQueryParams.search = this.search as string;
      this.$router.push({ name: homePageName });
      this.closeInput();
    },
  },
};
</script>

<template>
  <div class="header-search-wrapper">
    <Input
      :placeholder="$t('search.search')"
      icon="SearchIcon"
      label="header-search"
      :auto-focus="autoFocus"
      v-model="search"
      :items="words"
      :handle-choose-item="homeRedirect"
      @keydown.enter.prevent="() => homeRedirect()"
      @keydown.esc.prevent="closeInput"
    />
  </div>
</template>

<style lang="scss" scoped>
.header-search-wrapper {
  width: 40svw;
  display: flex;
  
  :deep(.input-wrapper) {
    width: 100%;
    display: flex;
  }

  :deep(.input) {
    width: 100%;
    display: flex;
    background-color: $neutrals-300;
    border-color: $neutrals-300;

    @include hover {
      background-color: $neutrals-100;
      border-color: $secondary-400;
    }

    &:focus-visible {
      outline-offset: -0.1rem;
      outline: $secondary-500 0.1rem solid;
      background-color: $neutrals-100;
    }
  }
}
</style>
