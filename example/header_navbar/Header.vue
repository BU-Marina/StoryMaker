<script lang="ts">
import { OnClickOutside } from '@vueuse/components';
import { mapActions, mapState, mapWritableState } from 'pinia';
import { useMediaQuery } from '@vueuse/core'

import { useGlobalActionsStore } from '@/app/store';

import { useUserStore } from '@/modules/user/store';
import { useAuthStore } from '@/modules/auth/store';
import { useNotificationsStore } from '@/modules/notifications/store';

import { Notification, NotificationsList } from '@/modules/notifications/ui';
import { UserProfileImage } from '@/modules/user/ui';

import { navbarItems } from './navbar-items';
import ProfileTools from './ProfileTools.vue';
import Navigation from './Navigation.vue';
import LanguageSwitcher from './LanguageSwitcher.vue';
import Search from './Search.vue';
import AddingTools from './AddingTools.vue';

export default {
  components: {
    Navigation,
    LanguageSwitcher,
    ProfileTools,
    OnClickOutside,
    Search,
    AddingTools,
    NotificationsList,
    Notification,
    UserProfileImage,
  },
  emits: ['localeUpdated', 'navbarOpened', 'navbarClosed'],
  setup() {
    const max1280Screen = useMediaQuery('(max-width: 1280px)');
    const max1260Screen = useMediaQuery('(max-width: 1260px)');

    return {
      max1280Screen,
      max1260Screen,
    }
  },
  computed: {
    ...mapState(useUserStore, ['user', 'authStatus']),
    ...mapWritableState(useAuthStore, ['authForm']),
    ...mapState(useNotificationsStore, ['notificationsCountUnseen']),
    ...mapWritableState(useNotificationsStore, ['closeNotificationsFunction', 'newNotification']),
    ...mapState(useGlobalActionsStore, ['isMobile']),
    authorized() {
      return this.$route.path !== '/';
    },
    headerItemsGap() {
      return this.max1280Screen ? '2.4rem' : '2.8rem';
    },
  },
  methods: {
    ...mapActions(useAuthStore, ['openAuthModal']),
    ...mapActions(useGlobalActionsStore, ['stopCarousel']),
    showSearchBar(event: MouseEvent) {
      this.manuallyOpenedSearch = true;
      this.searchBarActive = true;
    },
    hideSearchBar() {
      this.manuallyOpenedSearch = false;
      this.searchBarActive = false;
    },
    triggerHideSearchBar() {
      if (this.manuallyOpenedSearch) {
        this.hideSearchBar();
      }
    },
    openNavbar() {
      this.showNavbar = true;
      this.$emit('navbarOpened');
    },
    closeNavbar() {
      this.showNavbar = false;
      this.$emit('navbarClosed');
    },
    toggleAddingTools() {
      this.showAddingTools = !this.showAddingTools;
      this.addIconActive = !this.addIconActive;
    },
    closeAddingTools() {
      this.showAddingTools = false;
      this.addIconActive = false;
    },
    toggleProfileTools() {
      this.showProfileTools = !this.showProfileTools;
    },
    closeProfileTools() {
      this.showProfileTools = false;
    },
    updateLocale() {
      this.$emit('localeUpdated');
    },
    setNewNotificationInterval() {
      this.newNotificationInterval = window.setInterval(
        async () => {
          this.newNotificationTimer++;
          if (this.newNotificationTimer >= 5) {
            this.newNotification = undefined;
          }
        },
        1000
      );
    },
    resetNewNotificationInterval() {
      if (this.newNotificationInterval !== null) {
        window.clearInterval(this.newNotificationInterval);
      };
      this.newNotificationTimer = 0;
    },
    handleScroll() {
      // Only auto-manage search if user is authenticated (search is visible)
      if (!this.authStatus) return;
      
      const scrollY = window.scrollY || window.pageYOffset || document.documentElement.scrollTop;
      const isAtTop = scrollY <= 10;
      
      if (isAtTop) {
        // Reset manual flag when back at top so search can auto-open
        this.manuallyOpenedSearch = false;
        if (!this.searchBarActive) {
          this.searchBarActive = true;
        }
      } else if (!isAtTop && this.searchBarActive) {
        // Only auto-close if search was opened by scroll, not by user click
        if (!this.manuallyOpenedSearch) {
          this.searchBarActive = false;
        }
      }
    },
  },
  data() {
    return {
      showProfileTools: false,
      showAddingTools: false,
      searchBarActive: false,
      showNavbar: false,
      addIconActive: false,
      manuallyOpenedSearch: false, // Track if user manually opened search

      showNotifications: false,
      maxNotificationsCountUnseen: 9,
      newNotificationTimer: 0,
      newNotificationInterval: null as number | null,

      navbarItems,
      scrollHandler: null as (() => void) | null,
    }
  },
  mounted() {
    // Initialize search state based on initial scroll position
    if (this.authStatus && (window.scrollY || window.pageYOffset || document.documentElement.scrollTop) <= 10) {
      this.searchBarActive = true;
    }
    
    // Add scroll listener
    this.scrollHandler = () => {
      this.handleScroll();
    };
    window.addEventListener('scroll', this.scrollHandler, { passive: true });
  },
  beforeUnmount() {
    // Remove scroll listener
    if (this.scrollHandler) {
      window.removeEventListener('scroll', this.scrollHandler);
    }
  },
};
</script>

<template>
  <header class="header-mobile" v-if="isMobile">
    <div class="header__sector sector_left">
      <div style="width: 3.2rem; display: flex; align-items: center" v-if="authStatus">
        <svg-icon
          @click.stop="openNavbar"
          v-if="!showNavbar"
          name="BurgerMenuIcon"
          size="nm"
          hoverColor="var:primary-500"
          style="cursor: pointer"
        />
        <svg-icon
          @click.stop="closeNavbar"
          v-if="showNavbar"
          name="CloseIcon"
          size="nm"
          hoverColor="var:primary-500"
          style="cursor: pointer"
        />
      </div>

      <Logo :shorten="true" v-if="!authStatus" />
    </div>

    <div class="header__sector sector_right">
      <div class="header--user" v-if="authStatus">
        <div class="bell-icon-wrapper" @click="showNotifications = !showNotifications">
          <svg-icon
            name="BellVerticalIcon"
            size="lg"
            style="position: relative"
          />

          <div class="unseen-counter-wrapper mobile" v-if="notificationsCountUnseen > 0">
            <p class="unseen-counter one-line-text">
              {{
                notificationsCountUnseen > maxNotificationsCountUnseen
                  ? '9+'
                  : notificationsCountUnseen
              }}
            </p>
          </div>
        </div>

        <div class="profile-image-wrapper">
          <UserProfileImage :user="user" size="sm" @click.stop="toggleProfileTools" />
        </div>
      </div>

      <div class="header--auth-buttons" v-else>
        <TextButton
          :text="$t('auth.logIn')"
          type="button"
          @click.stop="
            async () => {
              authForm = 'login';
              openAuthModal();
              await stopCarousel();
            }
          "
        />
        <Button
          :text="$t('auth.signUp')"
          size="small"
          variant="primary"
          @click.stop="
            async () => {
              authForm = 'signup';
              openAuthModal();
              await stopCarousel();
            }
          "
        />
      </div>

      <Transition>
        <ProfileTools :handleClose="closeProfileTools" v-if="showProfileTools" />
      </Transition>

      <Transition>
        <OnClickOutside
          @trigger="showNotifications = false"
          class="notifications-list-wrapper click-wrapper"
          v-if="showNotifications"
        >
          <NotificationsList class="notifications-list" />
        </OnClickOutside>
      </Transition>
    </div>

    <Transition>
      <Notification
        class="new-notification mobile"
        :notification="newNotification"
        @vue:mounted="setNewNotificationInterval"
        @vue:unmounted="resetNewNotificationInterval"
        v-if="newNotification"
      />
    </Transition>
  </header>

  <header class="header" v-else>
    <div class="header__sector sector_left">
      <div style="width: 3.2rem; display: flex; align-items: center" v-if="authStatus">
        <svg-icon
          @click.stop="openNavbar"
          v-if="!showNavbar"
          name="BurgerMenuIcon"
          size="nm"
          hoverColor="var:primary-500"
          style="cursor: pointer"
        />
        <svg-icon
          @click.stop="closeNavbar"
          v-if="showNavbar"
          name="CloseIcon"
          size="md"
          hoverColor="var:primary-500"
          style="cursor: pointer"
        />
      </div>

      <Logo
        :class="{ 'logo-margin-left': !authStatus }"
        :shorten="max1260Screen"
      />

      <Transition>
        <div class="navbar" :class="{ show: showNavbar, mobile: isMobile }" v-if="showNavbar">
          <OnClickOutside @trigger="closeNavbar" class="navbar__wrapper">
            <ul class="navbar__list">
              <li v-for="navbarItem in navbarItems" class="navbar__item">
                <router-link
                  :to="{ name: navbarItem.link }"
                  class="navbar__item-content"
                  @click.stop="closeNavbar"
                >
                  <svg-icon
                    :name="navbarItem.icon"
                    :size="navbarItem.iconSize ? navbarItem.iconSize : 'md'"
                    class="navbar__item-icon"
                  />
                  <span class="navbar__item-name">
                    {{ $t(navbarItem.name) }}
                  </span>
                </router-link>
              </li>
            </ul>
          </OnClickOutside>
        </div>
      </Transition>
    </div>

    <div class="header__sectors-wrapper sector_right" style="justify-content: right; width: 100%">
      <div class="header__sector sector_center" v-if="authStatus" >
        <div class="header--tools" style="width: 100%">
          <div class="search-wrapper">
            <Transition name="search-expand">
              <OnClickOutside 
                @trigger="triggerHideSearchBar" 
                class="search-container" 
                v-if="searchBarActive"
              >
                <Search :close-input="hideSearchBar" :auto-focus="manuallyOpenedSearch" />
              </OnClickOutside>
            </Transition>

            <Transition name="search-icon">
              <IconButton
                icon="SearchIcon"
                :size="max1280Screen ? 'nm' : 'lg'"
                :iconSize="max1280Screen ? 'mdnm' : 'nm'"
                variant="secondary"
                @click.stop="showSearchBar"
                v-if="!searchBarActive"
              />
            </Transition>
          </div>

          <IconButton
            icon="AddIcon"
            :size="max1280Screen ? 'nm' : 'lg'"
            :iconSize="max1280Screen ? 'md' : 'nm'"
            variant="primary"
            :class="{ active: addIconActive }"
            @click.stop="toggleAddingTools"
          />
        </div>

        <Transition>
          <AddingTools :handleClose="closeAddingTools" v-if="showAddingTools" />
        </Transition>
      </div>

      <div class="header__sector sector_right">
        <div class="header--auth-buttons" v-if="!authStatus">
          <Button
            :text="$t('auth.logIn')"
            size="normal"
            variant="secondary"
            @click.stop="
              async () => {
                authForm = 'login';
                openAuthModal();
                await stopCarousel();
              }
            "
          />
          <Button
            :text="$t('auth.signUp')"
            size="normal"
            variant="primary"
            @click.stop="
              async () => {
                authForm = 'signup';
                openAuthModal();
                await stopCarousel();
              }
            "
          />
        </div>

        <div class="header--user" v-else>
          <OnClickOutside
            @trigger="showNotifications = false"
            class="notifications-icon-wrapper click-wrapper"
          >
            <IconButton
              icon="BellIcon"
              size="lg"
              icon-size="nm"
              variant="secondary"
              @click.stop="showNotifications = !showNotifications"
              style="position: relative"
            >
              <div class="unseen-counter-wrapper" v-if="notificationsCountUnseen > 0">
                <p class="unseen-counter one-line-text">
                  {{
                    notificationsCountUnseen > maxNotificationsCountUnseen
                      ? '9+'
                      : notificationsCountUnseen
                  }}
                </p>
              </div>
            </IconButton>

            <Transition>
              <NotificationsList class="notifications-list" v-if="showNotifications" />
            </Transition>

            <Transition>
              <Notification
                class="new-notification"
                :notification="newNotification"
                @vue:mounted="setNewNotificationInterval"
                @vue:unmounted="resetNewNotificationInterval"
                v-if="newNotification"
              />
            </Transition>
          </OnClickOutside>

          <div class="profile-image-wrapper">
            <UserProfileImage :user="user" size="nm" @click.stop="toggleProfileTools" />
          </div>
        </div>

        <Transition>
          <ProfileTools :handleClose="closeProfileTools" v-if="showProfileTools" />
        </Transition>
      </div>

      <!-- <div class="header__sector sector_right">
        <LanguageSwitcher class="header__language-switcher" @locale-updated="updateLocale" />
      </div> -->
    </div>
  </header>
</template>

<style lang="scss" scoped>
.header,
.header-mobile,
.navbar {
  --header-height: 10rem;
  --mobile-header-height: 8rem;
}

.header,
.header-mobile {
  @include header;
  gap: v-bind(headerItemsGap);

  .header__sectors-wrapper {
    display: flex;
    align-items: center;
    gap: v-bind(headerItemsGap);
  }

  .header__sector {
    position: relative;
    display: flex;
    gap: 1.2rem;
    align-items: center;
    background-color: #ffffffdd;
    backdrop-filter: blur(2px);
    box-shadow: $regular-shadow;
    padding: 1.6rem 2.4rem;
    border-radius: 12rem;
  }

  .sector_left {
    width: max-content;
  }

  .sector_center {

    .header--navigation {
      display: flex;
      gap: 1.2rem;
    }

    .header--tools {
      display: flex;
      gap: 1.2rem;
      position: relative;
    }
  }

  .sector_right {
    // margin-left: 100%;
    right: 0;
    // left: 100%;

    .header--auth-buttons {
      display: flex;
      gap: 1.6rem;
    }

    .header--user {
      display: flex;
      gap: 1.2rem;
      position: relative;
      align-items: center;
    }
  }

  .header__language-switcher {
    // position: relative;
    // display: flex;
    // min-height: 100%;
    // max-height: 100%;
    // height: 5.6rem;
    // width: 5.6rem;

    :deep(.language-switcher__dropdown) {
      // height: 100%;
      // height: 6.6rem;
      // width: 6.6rem;
      // align-items: center;
      // justify-content: center;
      background-color: $neutrals-200;
      // backdrop-filter: blur(2px);
      // box-shadow: $regular-shadow;
      padding-inline: 2rem;
      // border-radius: 12rem;
      // display: flex;
    }
  }
}

.header--user {
  .notifications-list {
    right: -2rem;
  }
}

.header-mobile {
  padding: 1.2rem 2rem;
  height: var(--mobile-header-height);
  z-index: 1001;

  .header--user {
    gap: 2rem !important;
  }

  .profile-tools-click-wrapper {
    top: calc(8rem - 1.2rem);
    right: 1.2rem;
    transform: none;
  }

  .notifications-list-wrapper {
    position: absolute;
    top: calc(100% - 0.8rem);
    right: 50%;
    transform: translateX(50%);
    z-index: 1000000000;

    :deep(.notifications) {
      position: relative;
      top: auto;
      right: auto;
      left: auto;
      transform: none;
    }
  }
}

.button {
  padding: 0;
  border: none;
  background-color: transparent;
  cursor: pointer;
}

.navbar {
  position: fixed;
  z-index: 20;
  top: calc(100% + 1.2rem);
  left: 0;
  background-color: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(4px);
  box-shadow: $regular-shadow;
  padding: 1.6rem 2.4rem;
  border-radius: $radius-3xl;

  min-width: 32rem;
  height: calc(100svh - var(--header-height));
  // background-color: $white-half-lucid;
  // box-shadow: $regular-shadow;
  // backdrop-filter: blur(4px);
  padding: 2.5rem;
  transition:
    left 0.3s,
    opacity 0.3s ease-out;

  &.mobile {
    top: var(--mobile-header-height);
    height: calc(100svh - var(--mobile-header-height) - 6.6rem);
    padding-bottom: 3.2rem;
  }

  &.show {
    opacity: 1;
    left: 0;
  }

  .navbar__content {
    height: 100%;
    width: 100%;
    backdrop-filter: blur(4px);
  }
}

.navbar__list {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow-y: auto;
  @include scroll;
}

.navbar__wrapper {
  height: 100%;
}

.navbar__item {
  height: 6rem;
  padding: 1.6rem 2.4rem 1.6rem 1.2rem;
  border-radius: $radius-md;
  cursor: pointer;
  display: flex;
  align-items: center;

  .navbar__item-content {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    gap: 1.2rem;

    background-color: transparent;
    border: 0.1rem solid transparent;
    cursor: pointer;

    .navbar__item-name {
      @include text-2;
    }
  }

  .navbar__item-icon {
    stroke-width: 0.2;
  }

  @include hover {
    background-color: $primary-300;
  }

  @include active {
    background-color: $primary-500;
  }
}

.unseen-counter {
  text-align: center;
  @include text-4;

  &-wrapper {
    display: flex;
    position: absolute;
    align-items: center;
    justify-content: center;
    top: -0.4rem;
    right: -0.4rem;
    padding: 0.4rem;
    width: 2.6rem;
    max-width: 2.6rem;
    height: 2.6rem;
    max-height: 2.6rem;
    color: $neutrals-100;
    background-color: $danger-500;
    border-radius: $radius-full;

    &.mobile {
      top: -0.8rem;
      right: -0.8rem;
    }
  }
}

.profile-image-wrapper {
  position: relative;
}

.bell-icon-wrapper {
  position: relative;
  display: flex;
}

.logo-margin-left {
  margin-left: 1.2rem;
}

.new-notification {
  position: absolute;
  margin-top: 1.6rem;
  margin-right: 0.8rem;
  width: max-content;
  right: -100%;
  left: auto;
  max-width: 40rem;
  padding: 2.4rem;

  &.mobile {
    position: fixed;
    min-width: calc(100svw - 0.8rem);
    max-height: 10rem;
    top: 6.4rem;
    left: 0.4rem;
    right: auto;
    margin: 0;
  }
}

.v-enter-active,
.v-leave-active {
  transition:
    opacity 0.2s,
    transform 0.4s ease;
}

.v-enter-from,
.v-leave-to {
  opacity: 0;
  transform: translateY(100px);
}

.v-enter-to,
.v-leave-from {
  opacity: 1;
  transform: translateY(0);
}

// Search wrapper - contains both search input and icon
.search-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  overflow: hidden;
  width: 100%;
  max-width: 80rem;
}

// Search bar expansion animation - expands leftward, closes rightward
.search-expand-enter-active {
  transition: 
    clip-path 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94),
    opacity 0.4s ease-out;
}

.search-expand-leave-active {
  transition: 
    clip-path 0.4s cubic-bezier(0.55, 0.06, 0.68, 0.19),
    opacity 0.3s ease-in;
}

.search-expand-enter-from {
  opacity: 0;
  clip-path: inset(0 100% 0 0);
}

.search-expand-leave-to {
  opacity: 0;
  clip-path: inset(0 0% 0 100%);
}

.search-expand-enter-to,
.search-expand-leave-from {
  opacity: 1;
  clip-path: inset(0 0% 0 0%);
}

.search-container {
  width: 100%;
  max-width: 80rem;
  min-width: max-content;
  display: flex;
  flex: 1;
}

// Search icon transition
.search-icon-enter-active {
  transition: 
    opacity 0.25s ease-out,
    transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
  transition-delay: 0.15s;
}

.search-icon-leave-active {
  transition: 
    opacity 0.2s ease-in,
    transform 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}

.search-icon-enter-from {
  opacity: 0;
  transform: scale(0.9) rotate(-90deg);
}

.search-icon-leave-to {
  opacity: 0;
  transform: scale(0.9) rotate(90deg);
}

.search-icon-enter-to,
.search-icon-leave-from {
  opacity: 1;
  transform: scale(1) rotate(0deg);
}
</style>
