<script lang="ts">
import { OnClickOutside } from '@vueuse/components';
import { mapActions, mapState } from 'pinia';

import { useGlobalActionsStore, useThemeStore } from '@/app/store';

export default {
  components: {
    OnClickOutside,
  },
  props: {
    handleClose: {
      type: Function,
      required: true,
    },
  },
  computed: {
    ...mapState(useThemeStore, ['theme']),
    themeButtonText(): string {
      return this.theme === 'dark'
        ? (this.$t('settings.themeLight') as string)
        : (this.$t('settings.themeDark') as string);
    },
  },
  methods: {
    ...mapActions(useGlobalActionsStore, ['global_clear']),
    ...mapActions(useThemeStore, ['setTheme', 'toggleTheme']),
    async handleExit() {
      await this.handleClose();
      await this.global_clear();

      this.$router.push('/landing');
    },
    handleSettings() {
      this.$router.push('/settings');
      this.handleClose();
    },
    handleTheme() {
      this.toggleTheme();
    },
  },
};
</script>

<template>
  <OnClickOutside @trigger.stop="() => handleClose()" class="profile-tools-click-wrapper">
    <div class="profile-tools">
      <!-- <button @click="handleTheme" class="profile-tools__button">
        <span class="profile-tools__theme-icon" :class="{ _dark: theme === 'dark' }" aria-hidden="true">◐</span>
        {{ themeButtonText }}
      </button> -->
      <button @click="handleSettings" class="profile-tools__button">
        <svg-icon name="SettingsIcon" size="nm" />
        {{ $t('settings.settings') }}
      </button>
      <button @click="handleExit" class="profile-tools__button">
        <svg-icon name="ExitIcon" size="nm" />
        {{ $t('auth.logOut') }}
      </button>
    </div>
  </OnClickOutside>
</template>

<style lang="scss" scoped>
.profile-tools-click-wrapper {
  position: absolute;
  top: calc(100% + 1.6rem);
  right: 0;
  z-index: 2;
}

.profile-tools {
  @include dropdown-list;
  position: relative;

  .profile-tools__button {
    @include dropdown-list-item;
  }

  .profile-tools__theme-icon {
    display: inline-block;
    font-size: 1.6rem;
    line-height: 1;
    margin-right: 0.4rem;
    transition: transform 0.2s ease;

    &._dark {
      transform: rotate(180deg);
    }
  }
}
</style>
