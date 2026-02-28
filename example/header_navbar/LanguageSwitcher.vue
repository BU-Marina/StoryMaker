<script lang="ts">
import { mapState } from 'pinia';

import { useGlobalActionsStore } from '@/app/store';

import { useLanguagesStore } from '@/modules/languages/store';

export default {
  emits: ['localeUpdated'],
  computed: {
    ...mapState(useLanguagesStore, ['globalLanguages']),
    ...mapState(useGlobalActionsStore, ['isMobile']),
  },
  methods: {
    updateLocale() {
      this.$emit('localeUpdated');
    },
    languageName(locale: string): string | undefined {
      return this.isMobile
        ? this.globalLanguages.find((language) => {
            return language.isocode.includes(locale);
          })?.name_local
        : locale;
    },
  },
};
</script>

<template>
  <div class="language-switcher">
    <Dropdown
      v-model="$i18n.locale"
      :items="
        $i18n.availableLocales.map((locale: string) => {
          return {
            value: locale,
            label: languageName(locale),
            icon_component: isMobile ? 'LanguageIcon' : undefined,
          };
        })
      "
      @update:modelValue="updateLocale"
      :noChevron="!isMobile"
      class="language-switcher__dropdown"
      :class="{ mobile: isMobile }"
    />
  </div>
</template>

<style lang="scss" scoped>
.language-switcher {
  display: flex;

  &__dropdown {
    padding-inline: 0;
    border-width: 0;
    min-height: 0;
    background-color: transparent;

    :deep(span) {
      @include tag-xxlarge;
    }

    :deep(.dropdown-item) {
      min-width: 4rem;

      span {
        @include tag-xlarge;
      }
    }

    :deep(.dropdown-menu) {
      width: max-content;
      top: calc(100% + 0.8rem);
      left: 1rem;
    }

    :deep(.selected-item) {
      &:hover {
        color: $primary-500;
      }
    }

    &.mobile {
      border-width: 0.1rem;
      padding: 1.2rem 1.6rem 1.2rem 1.2rem;

      :deep(span) {
        @include text-2;
        text-transform: none;
        color: $neutrals-800;
      }

      :deep(.dropdown-menu) {
        width: 100%;
      }
    }
  }
}
</style>
